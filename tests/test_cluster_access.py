"""다른 클러스터(클러스터 관리에 추가된 것)의 터미널 — clusterId 해석·권한·허용 목록·노드 셸 네임스페이스."""

import datetime as dt

import jwt
import pytest

from app import cluster_access, kube_exec, node_shell

KUBECONFIG = """
apiVersion: v1
kind: Config
current-context: test
contexts:
- name: test
  context: {cluster: test, user: admin}
clusters:
- name: test
  cluster: {server: "https://10.74.89.47:6443", insecure-skip-tls-verify: true}
users:
- name: admin
  user: {token: remote-token}
"""


@pytest.fixture(autouse=True)
def _remote(monkeypatch):
    cluster_access.clear_cache()
    monkeypatch.setattr(
        cluster_access,
        "_credentials",
        lambda cid: {"clusterId": cid, "apiServerUrl": "https://10.74.89.47:6443", "kubeconfig": KUBECONFIG},
    )
    yield
    cluster_access.clear_cache()


def test_remote_pod_status_skips_platform_allowlist(client, monkeypatch):
    seen = {}

    def fake(ns, pod, access=None):
        seen["server"] = access.server
        return {"phase": "Running", "ready": True, "startedAt": "", "reason": "", "containers": []}

    monkeypatch.setattr(kube_exec, "pod_status", fake)
    res = client.get("/api/v1/terminals/pod-status?namespace=kube-system&pod=coredns&clusterId=c-remote")
    assert res.status_code == 200, res.get_json()
    assert res.get_json()["available"] is True
    assert seen["server"] == "https://10.74.89.47:6443"


def test_cluster_identity_of_another_cluster(client, monkeypatch):
    monkeypatch.setattr(node_shell, "node_uids", lambda access=None: ["vm-node-uid"] if not access.local else [])
    body = client.get("/api/v1/terminals/cluster-identity?clusterId=c-remote").get_json()
    assert body["available"] is True and body["nodeUids"] == ["vm-node-uid"] and body["remote"] is True


def _token(**claims):
    now = dt.datetime.now(dt.UTC)
    return jwt.encode({"sub": "u1", "exp": now + dt.timedelta(minutes=5), **claims}, "s3cret", algorithm="HS256")


def test_remote_requires_admin_or_cluster_permission(app, client, monkeypatch):
    app.config.update(AUTH_DISABLED=False, JWT_SECRET="s3cret")
    monkeypatch.setattr(kube_exec, "pod_status", lambda ns, pod, **_kw: None)
    url = "/api/v1/terminals/pod-status?namespace=team-x&pod=p&clusterId=c-remote"
    assert client.get(url, headers={"Authorization": f"Bearer {_token(roleIds=['seed-user'])}"}).status_code == 403
    assert client.get(url, headers={"Authorization": f"Bearer {_token(roleIds=['seed-admin'])}"}).status_code == 200
    manager = _token(roleIds=["r"], permissions=["k8s-cluster.cluster.manage"])
    assert client.get(url, headers={"Authorization": f"Bearer {manager}"}).status_code == 200
    identity = client.get(
        "/api/v1/terminals/cluster-identity?clusterId=c-remote",
        headers={"Authorization": f"Bearer {_token(roleIds=['seed-user'])}"},
    ).get_json()
    assert identity["available"] is False and identity["code"] == "FORBIDDEN"


def test_node_shell_creates_its_namespace_on_another_cluster(app, monkeypatch):
    calls = []

    def fake(method, path, payload=None, access=None):
        calls.append((method, path))
        if method == "GET" and path.startswith("/api/v1/namespaces/"):
            raise node_shell.ExecError("대상을 찾을 수 없습니다.")
        return {}

    monkeypatch.setattr(node_shell, "_request", fake)
    with app.test_request_context("/?clusterId=c-remote"):
        access = cluster_access.resolve("c-remote")
        node_shell.create_debug_pod("oncloud-test", "u1", access=access)
    assert ("POST", "/api/v1/namespaces") in calls
    assert any(m == "POST" and p.endswith("/pods") for m, p in calls)


# --- 네임스페이스 권한 설정(웹 터미널, 클러스터별 — volume-service 0.7.0) --------------------------------
@pytest.fixture
def grants(app, monkeypatch):
    from app import granted

    granted.reset()
    app.config.update(AUTH_DISABLED=False, JWT_SECRET="s3cret", VOLUME_SERVICE_URL="http://volume/api/v1")
    table = {"": ["team-a"], "c-remote": ["team-x"]}
    calls = []
    monkeypatch.setattr(granted, "_fetch", lambda key: calls.append(key) or list(table.get(key, [])))
    yield table, calls
    granted.reset()


def test_remote_grant_opens_terminal_for_plain_users(app, client, grants, monkeypatch):
    monkeypatch.setattr(kube_exec, "pod_status", lambda ns, pod, **_kw: None)
    plain = {"Authorization": f"Bearer {_token(roleIds=['seed-user'])}"}
    ok = client.get("/api/v1/terminals/pod-status?namespace=team-x&pod=p&clusterId=c-remote", headers=plain)
    assert ok.status_code == 200, ok.get_json()
    no = client.get("/api/v1/terminals/pod-status?namespace=team-a&pod=p&clusterId=c-remote", headers=plain)
    assert no.status_code == 403
    listed = client.get("/api/v1/terminals/namespaces?clusterId=c-remote", headers=plain).get_json()["items"]
    assert listed == ["team-x"]


def test_platform_cluster_id_is_resolved_before_refusing_plain_users(app, client, grants, monkeypatch):
    app.config["LOCAL_API_SERVER_URLS"] = ("https://10.74.89.47:6443",)
    monkeypatch.setattr(kube_exec, "in_cluster", lambda: True)
    monkeypatch.setattr(kube_exec, "pod_status", lambda ns, pod, **_kw: None)
    plain = {"Authorization": f"Bearer {_token(roleIds=['seed-user'])}"}
    for ns in (app.config["ALLOWED_NAMESPACES"][0], "team-a"):
        res = client.get(f"/api/v1/terminals/pod-status?namespace={ns}&pod=p&clusterId=c-platform", headers=plain)
        assert res.status_code == 200, (ns, res.get_json())


def test_grants_are_read_once_until_restart(app, client, grants, monkeypatch):
    table, calls = grants
    monkeypatch.setattr(kube_exec, "in_cluster", lambda: True)
    monkeypatch.setattr(kube_exec, "pod_status", lambda ns, pod, **_kw: None)
    plain = {"Authorization": f"Bearer {_token(roleIds=['seed-user'])}"}
    assert client.get("/api/v1/terminals/pod-status?namespace=team-a&pod=p", headers=plain).status_code == 200
    table[""] = ["team-b"]
    assert client.get("/api/v1/terminals/pod-status?namespace=team-b&pod=p", headers=plain).status_code == 403
    assert calls == [""]


def test_remote_system_namespaces_are_admin_only(app, client, monkeypatch):
    """다른 클러스터의 kube-*·default 는 클러스터 관리 권한자에게도 닫힌다 — 관리자만."""
    app.config.update(AUTH_DISABLED=False, JWT_SECRET="s3cret")
    monkeypatch.setattr(kube_exec, "pod_status", lambda ns, pod, **_kw: None)
    admin = {"Authorization": f"Bearer {_token(roleIds=['seed-admin'])}"}
    manager = {"Authorization": f"Bearer {_token(roleIds=['r'], permissions=['k8s-cluster.cluster.manage'])}"}
    plain = {"Authorization": f"Bearer {_token(roleIds=['seed-user'])}"}
    for ns in ("kube-system", "kube-flannel", "default"):
        url = f"/api/v1/terminals/pod-status?namespace={ns}&pod=p&clusterId=c-remote"
        assert client.get(url, headers=admin).status_code == 200, ns
        res = client.get(url, headers=manager)
        assert res.status_code == 403 and res.get_json()["code"] == "ADMIN_ONLY", ns
        assert client.get(url, headers=plain).get_json()["code"] == "FORBIDDEN", ns


# --- 서비스 토큰 — IAM 에서만 받는다(공용 시크릿 HS256 자체 서명은 없앴다) ---------------------------------
def test_credentials_call_uses_iam_service_token(app, monkeypatch):
    import io
    import urllib.request

    from app import iam_service

    seen = []

    def fake_urlopen(req, timeout=None):
        seen.append((req.full_url, req.get_header("Authorization")))
        return io.BytesIO(b'{"clusterId": "c-remote", "kubeconfig": ""}')

    monkeypatch.undo()  # 이 파일의 autouse 픽스처가 _credentials 를 갈아끼웠다면 되돌린다
    monkeypatch.setattr(iam_service, "client_token", lambda config, **_kw: "iam-service-token")
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    app.config["K8S_CLUSTER_SERVICE_URL"] = "http://k8s-cluster.test/api/v1"
    with app.app_context():
        assert cluster_access._credentials("c-remote")["clusterId"] == "c-remote"  # noqa: SLF001
    assert seen == [("http://k8s-cluster.test/api/v1/clusters/c-remote/credentials", "Bearer iam-service-token")]


def test_credentials_fail_as_cluster_access_error_without_iam_token(app, monkeypatch):
    """IAM 토큰을 받지 못하면 ClusterAccessError — 호출하지 않고, JWT_SECRET 이 있어도 자체 서명하지 않는다."""
    import urllib.request

    import jwt as pyjwt

    from app import iam_service

    def forbidden(*args, **kwargs):
        raise AssertionError("IAM 토큰이 없는데 호출하거나 자체 서명했다")

    monkeypatch.undo()
    monkeypatch.setattr(iam_service, "client_token", lambda config, **_kw: None)
    monkeypatch.setattr(urllib.request, "urlopen", forbidden)
    monkeypatch.setattr(pyjwt, "encode", forbidden)
    app.config.update(K8S_CLUSTER_SERVICE_URL="http://k8s-cluster.test/api/v1", JWT_SECRET="s3cret")
    with app.app_context():
        with pytest.raises(iam_service.ServiceTokenUnavailable):
            cluster_access._service_token()  # noqa: SLF001
        with pytest.raises(cluster_access.ClusterAccessError, match="IAM 서비스 토큰"):
            cluster_access._credentials("c-remote")  # noqa: SLF001


def test_grants_are_empty_when_iam_token_unavailable(app, monkeypatch):
    """권한 설정 조회도 IAM 토큰이 없으면 읽지 못한 것으로 다룬다 — 예외를 올리지 않고 []."""
    import urllib.request

    from app import granted, iam_service

    def forbidden(*args, **kwargs):
        raise AssertionError("IAM 토큰이 없는데 volume-service 를 불렀다")

    monkeypatch.undo()
    granted.reset()
    monkeypatch.setattr(iam_service, "client_token", lambda config, **_kw: None)
    monkeypatch.setattr(urllib.request, "urlopen", forbidden)
    app.config.update(VOLUME_SERVICE_URL="http://volume.test/api/v1", JWT_SECRET="s3cret")
    with app.app_context():
        assert granted.granted("") == []
    granted.reset()
