"""오류 메시지 번역 카탈로그 — scripts/i18n/build_server_catalogs.py 가 생성한다. 직접 고치지 않는다."""

CATALOG = {
 "exact": {
  "Pod 를 찾을 수 없습니다.": {
   "en": "Pod not found.",
   "es": "No se encontró el Pod.",
   "ja": "Pod が見つかりません。",
   "zh": "未找到 Pod。"
  },
  "Pod 를 찾을 수 없습니다. 이미 종료된 배포의 Pod 는 클러스터에 남아 있지 않습니다.": {
   "en": "Pod not found. Pods of deployments that have already ended no longer remain in the cluster.",
   "es": "No se encontró el Pod. Los Pods de despliegues ya finalizados no permanecen en el clúster.",
   "ja": "Pod が見つかりません。すでに終了したデプロイの Pod はクラスターに残っていません。",
   "zh": "未找到 Pod。已结束部署的 Pod 不会保留在集群中。"
  },
  "Pod 에 접속하지 못했습니다.": {
   "en": "Could not connect to the Pod.",
   "es": "No se pudo conectar con el Pod.",
   "ja": "Pod に接続できませんでした。",
   "zh": "无法连接到 Pod。"
  },
  "k8s API 에 연결할 수 없습니다.": {
   "en": "Cannot connect to the k8s API.",
   "es": "No se puede conectar con la API de k8s.",
   "ja": "k8s API に接続できません。",
   "zh": "无法连接到 k8s API。"
  },
  "kubeconfig 를 해석할 수 없습니다(YAML 오류).": {
   "en": "Cannot parse the kubeconfig (YAML error).",
   "es": "No se puede interpretar el kubeconfig (error de YAML).",
   "ja": "kubeconfig を解釈できません (YAML エラー)。",
   "zh": "无法解析 kubeconfig (YAML 错误)。"
  },
  "kubeconfig 에 API 서버 주소(server)가 없습니다.": {
   "en": "The kubeconfig has no API server address (server).",
   "es": "El kubeconfig no tiene dirección del servidor de API (server).",
   "ja": "kubeconfig に API サーバーアドレス (server) がありません。",
   "zh": "kubeconfig 中没有 API 服务器地址 (server)。"
  },
  "kubeconfig 형식이 올바르지 않습니다.": {
   "en": "The kubeconfig format is invalid.",
   "es": "El formato del kubeconfig no es válido.",
   "ja": "kubeconfig の形式が正しくありません。",
   "zh": "kubeconfig 格式无效。"
  },
  "namespace 와 pod 는 필수입니다.": {
   "en": "namespace and pod are required.",
   "es": "namespace y pod son obligatorios.",
   "ja": "namespaceとpodは必須です。",
   "zh": "namespace和pod为必填项。"
  },
  "node 파라미터가 필요합니다.": {
   "en": "The node parameter is required.",
   "es": "Se requiere el parámetro node.",
   "ja": "nodeパラメータが必要です。",
   "zh": "需要node参数。"
  },
  "권한이 없습니다.": {
   "en": "You do not have permission.",
   "es": "No tiene permiso.",
   "ja": "権限がありません。",
   "zh": "没有权限。"
  },
  "내부 서버 오류가 발생했습니다.": {
   "en": "An internal server error occurred.",
   "es": "Se produjo un error interno del servidor.",
   "ja": "内部サーバーエラーが発生しました。",
   "zh": "发生内部服务器错误。"
  },
  "노드를 찾을 수 없습니다.": {
   "en": "The node could not be found.",
   "es": "No se encontró el nodo.",
   "ja": "ノードが見つかりません。",
   "zh": "找不到该节点。"
  },
  "다른 클러스터에 붙을 설정(K8S_CLUSTER_SERVICE_URL)이 없습니다.": {
   "en": "There is no setting for connecting to another cluster (K8S_CLUSTER_SERVICE_URL).",
   "es": "No hay configuración para conectarse a otro clúster (K8S_CLUSTER_SERVICE_URL).",
   "ja": "別のクラスターに接続するための設定(K8S_CLUSTER_SERVICE_URL)がありません。",
   "zh": "没有连接其他集群的设置(K8S_CLUSTER_SERVICE_URL)。"
  },
  "대상을 찾을 수 없습니다.": {
   "en": "The target could not be found.",
   "es": "No se encontró el destino.",
   "ja": "対象が見つかりません。",
   "zh": "找不到目标。"
  },
  "등록되지 않은 클러스터입니다.": {
   "en": "This cluster is not registered.",
   "es": "Este clúster no está registrado.",
   "ja": "登録されていないクラスターです。",
   "zh": "未注册的集群。"
  },
  "실행 중인 Pod 에만 터미널을 열 수 있습니다.": {
   "en": "A terminal can only be opened on a running Pod.",
   "es": "Solo se puede abrir un terminal en un Pod en ejecución.",
   "ja": "ターミナルは実行中の Pod でのみ開けます。",
   "zh": "只能在运行中的 Pod 上打开终端。"
  },
  "이 Pod 를 조회할 권한이 없습니다.": {
   "en": "You do not have permission to view this Pod.",
   "es": "No tiene permiso para consultar este Pod.",
   "ja": "このPodを参照する権限がありません。",
   "zh": "您无权查看此 Pod。"
  },
  "이 Pod 에 접속할 권한이 없습니다.": {
   "en": "You do not have permission to connect to this Pod.",
   "es": "No tiene permiso para conectarse a este Pod.",
   "ja": "このPodに接続する権限がありません。",
   "zh": "您无权连接到此 Pod。"
  },
  "이 클러스터에 등록된 kubeconfig 가 없습니다. 클러스터 관리에서 등록하세요.": {
   "en": "No kubeconfig is registered for this cluster. Register one in Cluster Management.",
   "es": "No hay ningún kubeconfig registrado para este clúster. Regístrelo en la gestión de clústeres.",
   "ja": "このクラスターに登録されたkubeconfigがありません。クラスター管理で登録してください。",
   "zh": "此集群未注册 kubeconfig。请在集群管理中注册。"
  },
  "인증이 필요합니다.": {
   "en": "Authentication is required.",
   "es": "Se requiere autenticación.",
   "ja": "認証が必要です。",
   "zh": "需要身份验证。"
  },
  "클러스터 관리 서비스에 연결할 수 없습니다.": {
   "en": "Cannot connect to the cluster management service.",
   "es": "No se puede conectar con el servicio de gestión de clústeres.",
   "ja": "クラスター管理サービスに接続できません。",
   "zh": "无法连接到集群管理服务。"
  },
  "클러스터 밖에서는 노드 셸을 열 수 없습니다.": {
   "en": "A node shell cannot be opened outside the cluster.",
   "es": "No se puede abrir una shell de nodo fuera del clúster.",
   "ja": "クラスター外ではノードシェルを開けません。",
   "zh": "在集群外无法打开节点 shell。"
  },
  "클러스터 밖에서는 터미널을 열 수 없습니다.": {
   "en": "A terminal cannot be opened outside the cluster.",
   "es": "No se puede abrir una terminal fuera del clúster.",
   "ja": "クラスター外ではターミナルを開けません。",
   "zh": "在集群外无法打开终端。"
  },
  "클러스터 접속 정보 형식이 올바르지 않습니다.": {
   "en": "The cluster connection information format is invalid.",
   "es": "El formato de la información de conexión del clúster no es válido.",
   "ja": "クラスター接続情報の形式が正しくありません。",
   "zh": "集群连接信息格式无效。"
  },
  "터미널 의존성이 설치되지 않았습니다.": {
   "en": "Terminal dependencies are not installed.",
   "es": "Las dependencias de la terminal no están instaladas.",
   "ja": "ターミナルの依存関係がインストールされていません。",
   "zh": "未安装终端依赖项。"
  }
 },
 "patterns": [
  {
   "en": "Failed to get the Pod status ({0}).",
   "es": "No se pudo obtener el estado del Pod ({0}).",
   "ja": "Podの状態を取得できませんでした({0})。",
   "ko": "Pod 상태를 가져오지 못했습니다({0}).",
   "re": "^Pod\\ 상태를\\ 가져오지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "获取 Pod 状态失败({0})。"
  },
  {
   "en": "Unable to parse {0} in the kubeconfig.",
   "es": "No se puede interpretar {0} del kubeconfig.",
   "ja": "kubeconfigの{0}を解析できません。",
   "ko": "kubeconfig 의 {0} 를 해석할 수 없습니다.",
   "re": "^kubeconfig\\ 의\\ (.+?)\\ 를\\ 해석할\\ 수\\ 없습니다\\.$",
   "zh": "无法解析 kubeconfig 中的 {0}。"
  },
  {
   "en": "Permission denied: {0}",
   "es": "Permiso denegado: {0}",
   "ja": "権限がありません: {0}",
   "ko": "권한이 없습니다: {0}",
   "re": "^권한이\\ 없습니다:\\ (.+?)$",
   "zh": "没有权限: {0}"
  },
  {
   "en": "Node '{0}' was not found.",
   "es": "No se encontró el nodo '{0}'.",
   "ja": "ノード '{0}' が見つかりません。",
   "ko": "노드 '{0}' 를 찾을 수 없습니다.",
   "re": "^노드\\ '(.+?)'\\ 를\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到节点 '{0}'。"
  },
  {
   "en": "The node shell Pod ended with {0}.",
   "es": "El Pod de shell del nodo finalizó con {0}.",
   "ja": "ノードシェル Pod が {0} で終了しました。",
   "ko": "노드 셸 Pod 가 {0} 로 끝났습니다.",
   "re": "^노드\\ 셸\\ Pod\\ 가\\ (.+?)\\ 로\\ 끝났습니다\\.$",
   "zh": "节点 Shell Pod 以 {0} 结束。"
  },
  {
   "en": "The node shell Pod did not start in time{0}.",
   "es": "El Pod de shell del nodo no se inició a tiempo{0}.",
   "ja": "ノードシェル Pod が時間内に起動しませんでした{0}。",
   "ko": "노드 셸 Pod 가 시간 안에 뜨지 않았습니다{0}.",
   "re": "^노드\\ 셸\\ Pod\\ 가\\ 시간\\ 안에\\ 뜨지\\ 않았습니다(.+?)\\.$",
   "zh": "节点 Shell Pod 未在规定时间内启动{0}。"
  },
  {
   "en": "The '{0}' permission is required for this operation.",
   "es": "Esta operación requiere el permiso '{0}'.",
   "ja": "この操作には '{0}' 権限が必要です。",
   "ko": "이 작업에는 '{0}' 권한이 필요합니다.",
   "re": "^이\\ 작업에는\\ '(.+?)'\\ 권한이\\ 필요합니다\\.$",
   "zh": "此操作需要 '{0}' 权限。"
  },
  {
   "en": "Failed to get cluster connection information ({0}).",
   "es": "No se pudo obtener la información de conexión del clúster ({0}).",
   "ja": "クラスター接続情報を取得できませんでした({0})。",
   "ko": "클러스터 접속 정보를 가져오지 못했습니다({0}).",
   "re": "^클러스터\\ 접속\\ 정보를\\ 가져오지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "无法获取集群连接信息({0})。"
  }
 ]
}
