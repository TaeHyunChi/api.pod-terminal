"""오류 메시지 번역 카탈로그(전 서비스 합본) — scripts/i18n/build_server_catalogs.py 가 생성한다. 직접 고치지 않는다."""

CATALOG = {
 "exact": {
  " (결재 승인을 기다리세요)": {
   "en": " (please wait for approval)",
   "es": " (espere la aprobación)",
   "ja": " (承認をお待ちください)",
   "zh": " (请等待审批通过)"
  },
  " — 'Agent 런타임 템플릿 (LangGraph)' 의 구조(app/ · wsgi.py · entrypoint.sh · requirements.txt)를 따르세요.": {
   "en": " — Follow the structure of the 'Agent Runtime Template (LangGraph)' (app/ · wsgi.py · entrypoint.sh · requirements.txt).",
   "es": " — Siga la estructura de la «Plantilla de runtime de Agent (LangGraph)» (app/ · wsgi.py · entrypoint.sh · requirements.txt).",
   "ja": " — 「Agent ランタイムテンプレート (LangGraph)」の構成 (app/ · wsgi.py · entrypoint.sh · requirements.txt) に従ってください。",
   "zh": " — 请遵循“Agent 运行时模板 (LangGraph)”的结构 (app/ · wsgi.py · entrypoint.sh · requirements.txt)。"
  },
  " — paramsSchema 를 참조해 params 로 전달하세요.": {
   "en": " — Refer to paramsSchema and pass the values as params.",
   "es": " — Consulte paramsSchema y páselo como params.",
   "ja": " — paramsSchema を参照して params で渡してください。",
   "zh": " — 请参考 paramsSchema,通过 params 传递。"
  },
  " — workflowInputs 로 함께 저장해야 합니다(워크플로우 호출 가이드라인).": {
   "en": " — It must also be saved as workflowInputs (workflow invocation guideline).",
   "es": " — También debe guardarse como workflowInputs (guía de invocación de flujos de trabajo).",
   "ja": " — workflowInputs としても一緒に保存する必要があります (ワークフロー呼び出しガイドライン)。",
   "zh": " — 必须同时保存为 workflowInputs (工作流调用指南)。"
  },
  "\"displayName\" 이 없어 화면에 사용자 id 를 보여 줍니다.": {
   "en": "\"displayName\" is missing, so the user id is shown on screen.",
   "es": "Falta \"displayName\", por lo que se muestra el id de usuario en pantalla.",
   "ja": "\"displayName\" がないため、画面にユーザー id を表示します。",
   "zh": "缺少 \"displayName\"，因此在界面上显示用户 id。"
  },
  "\"success\" 가 true 가 아닙니다 — 아이디/비밀번호가 틀린 것으로 처리됩니다.": {
   "en": "\"success\" is not true — this is treated as a wrong ID/password.",
   "es": "\"success\" no es true: se trata como ID/contraseña incorrectos.",
   "ja": "\"success\" が true ではありません — ID/パスワードの誤りとして扱われます。",
   "zh": "\"success\" 不为 true — 将视为账号/密码错误。"
  },
  "\"success\" 는 불리언 true 를 권장합니다(지금은 참으로 읽히는 다른 값).": {
   "en": "Boolean true is recommended for \"success\" (currently another value that reads as truthy).",
   "es": "Se recomienda el booleano true para \"success\" (ahora es otro valor que se interpreta como verdadero).",
   "ja": "\"success\" にはブール値 true を推奨します(現在は真と解釈される別の値です)。",
   "zh": "\"success\" 建议使用布尔值 true(当前是被视为真的其他值)。"
  },
  "\"userId\" 가 없어 입력한 아이디를 사용자 id 로 씁니다.": {
   "en": "\"userId\" is missing, so the entered ID is used as the user id.",
   "es": "Falta \"userId\", por lo que se usa el ID introducido como id de usuario.",
   "ja": "\"userId\" がないため、入力した ID をユーザー id として使用します。",
   "zh": "缺少 \"userId\"，因此将输入的账号用作用户 id。"
  },
  "--all 또는 --agent <id> 를 주세요.": {
   "en": "Provide --all or --agent <id>.",
   "es": "Indique --all o --agent <id>.",
   "ja": "--all または --agent <id> を指定してください。",
   "zh": "请提供 --all 或 --agent <id>。"
  },
  "--project-id 는 64자 이하의 [A-Za-z0-9._-] 값이어야 합니다(앞뒤는 영숫자).": {
   "en": "--project-id must be a value of 64 characters or fewer using [A-Za-z0-9._-] (starting and ending with an alphanumeric character).",
   "es": "--project-id debe ser un valor de 64 caracteres o menos con [A-Za-z0-9._-] (debe empezar y terminar con un carácter alfanumérico).",
   "ja": "--project-id は 64 文字以下の [A-Za-z0-9._-] の値である必要があります (先頭と末尾は英数字)。",
   "zh": "--project-id 必须是不超过 64 个字符的 [A-Za-z0-9._-] 值 (首尾须为字母或数字)。"
  },
  ".git 폴더는 다룰 수 없습니다": {
   "en": "The .git folder cannot be handled.",
   "es": "No se puede manejar la carpeta .git.",
   "ja": ".git フォルダーは扱えません。",
   "zh": "无法处理 .git 文件夹。"
  },
  "8080 은 워크스페이스(code-server)가 사용하는 포트입니다.": {
   "en": "Port 8080 is used by the workspace (code-server).",
   "es": "El puerto 8080 lo utiliza el espacio de trabajo (code-server).",
   "ja": "8080 番ポートはワークスペース (code-server) が使用しています。",
   "zh": "8080 端口由工作区 (code-server) 使用。"
  },
  "A 와 B 는 다른 버전이어야 합니다.": {
   "en": "A and B must be different versions.",
   "es": "A y B deben ser versiones distintas.",
   "ja": "A と B は異なるバージョンである必要があります。",
   "zh": "A 和 B 必须是不同的版本。"
  },
  "A/B 실험이 진행 중입니다. 먼저 실험을 끝내세요.": {
   "en": "An A/B experiment is in progress. Please end the experiment first.",
   "es": "Hay un experimento A/B en curso. Finalice primero el experimento.",
   "ja": "A/B 実験が進行中です。先に実験を終了してください。",
   "zh": "A/B 实验正在进行中。请先结束实验。"
  },
  "AGENT_RUNTIME_IMAGE 에서 런타임 판을 읽지 못했습니다.": {
   "en": "Could not read the runtime version from AGENT_RUNTIME_IMAGE.",
   "es": "No se pudo leer la versión del runtime desde AGENT_RUNTIME_IMAGE.",
   "ja": "AGENT_RUNTIME_IMAGE からランタイムのバージョンを読み取れませんでした。",
   "zh": "无法从 AGENT_RUNTIME_IMAGE 读取运行时版本。"
  },
  "AGENT_SERVICE_URL 이 설정되지 않았습니다.": {
   "en": "AGENT_SERVICE_URL is not set.",
   "es": "AGENT_SERVICE_URL no está configurada.",
   "ja": "AGENT_SERVICE_URL が設定されていません。",
   "zh": "未设置 AGENT_SERVICE_URL。"
  },
  "API 키 암호화 마스터키가 설정되지 않아 요청을 처리할 수 없습니다.": {
   "en": "The request cannot be processed because the API key encryption master key is not set.",
   "es": "No se puede procesar la solicitud porque no está configurada la clave maestra de cifrado de claves de API.",
   "ja": "API キー暗号化マスターキーが設定されていないため、リクエストを処理できません。",
   "zh": "未设置 API 密钥加密主密钥,无法处理请求。"
  },
  "API 키 암호화 마스터키가 설정되지 않아 키를 저장할 수 없습니다.": {
   "en": "The key cannot be saved because the API key encryption master key is not set.",
   "es": "No se puede guardar la clave porque no está configurada la clave maestra de cifrado de claves de API.",
   "ja": "API キー暗号化マスターキーが設定されていないため、キーを保存できません。",
   "zh": "未设置 API 密钥加密主密钥,无法保存密钥。"
  },
  "API 키가 올바르지 않습니다.": {
   "en": "The API key is invalid.",
   "es": "La clave de API no es válida.",
   "ja": "API キーが正しくありません。",
   "zh": "API 密钥无效。"
  },
  "API 키를 검증하지 못했습니다.": {
   "en": "Could not verify the API key.",
   "es": "No se pudo verificar la clave de API.",
   "ja": "API キーを検証できませんでした。",
   "zh": "无法验证 API 密钥。"
  },
  "API 키를 찾을 수 없습니다.": {
   "en": "API key not found.",
   "es": "No se encontró la clave de API.",
   "ja": "API キーが見つかりません。",
   "zh": "未找到 API 密钥。"
  },
  "API 키의 서빙을 찾을 수 없습니다.": {
   "en": "The serving for the API key was not found.",
   "es": "No se encontró el serving de la clave de API.",
   "ja": "API キーのサービングが見つかりません。",
   "zh": "未找到该 API 密钥对应的服务。"
  },
  "AUTH_SERVICE_URL 이 설정되지 않았습니다.": {
   "en": "AUTH_SERVICE_URL is not set.",
   "es": "AUTH_SERVICE_URL no está configurada.",
   "ja": "AUTH_SERVICE_URL が設定されていません。",
   "zh": "未设置 AUTH_SERVICE_URL。"
  },
  "Access URL 서명 키가 없습니다.": {
   "en": "There is no Access URL signing key.",
   "es": "No hay clave de firma de Access URL.",
   "ja": "Access URL 署名キーがありません。",
   "zh": "没有 Access URL 签名密钥。"
  },
  "Airflow 토큰 발급 응답에 access_token 이 없습니다.": {
   "en": "The Airflow token response does not contain access_token.",
   "es": "La respuesta de emisión de token de Airflow no contiene access_token.",
   "ja": "Airflow のトークン発行レスポンスに access_token がありません。",
   "zh": "Airflow 令牌签发响应中没有 access_token。"
  },
  "Airflow 트리거 응답에 dag_run_id 가 없습니다.": {
   "en": "The Airflow trigger response does not contain dag_run_id.",
   "es": "La respuesta de activación de Airflow no contiene dag_run_id.",
   "ja": "Airflow のトリガーレスポンスに dag_run_id がありません。",
   "zh": "Airflow 触发响应中没有 dag_run_id。"
  },
  "Authorization: Bearer <token> 헤더가 필요합니다.": {
   "en": "The Authorization: Bearer <token> header is required.",
   "es": "Se requiere el encabezado Authorization: Bearer <token>.",
   "ja": "Authorization: Bearer <token> ヘッダーが必要です。",
   "zh": "需要 Authorization: Bearer <token> 请求头。"
  },
  "BOARD_SERVICE_URL 이 설정되지 않았습니다.": {
   "en": "BOARD_SERVICE_URL is not set.",
   "es": "BOARD_SERVICE_URL no está configurada.",
   "ja": "BOARD_SERVICE_URL が設定されていません。",
   "zh": "未设置 BOARD_SERVICE_URL。"
  },
  "Bearer 토큰이 필요합니다.": {
   "en": "A Bearer token is required.",
   "es": "Se requiere un token Bearer.",
   "ja": "Bearer トークンが必要です。",
   "zh": "需要 Bearer 令牌。"
  },
  "CSV 에 데이터 행이 없습니다(헤더만 있음).": {
   "en": "The CSV has no data rows (header only).",
   "es": "El CSV no tiene filas de datos (solo encabezado).",
   "ja": "CSV にデータ行がありません (ヘッダーのみ)。",
   "zh": "CSV 中没有数据行 (仅有表头)。"
  },
  "CSV 첫 줄(헤더)이 비어 있습니다.": {
   "en": "The first line (header) of the CSV is empty.",
   "es": "La primera línea (encabezado) del CSV está vacía.",
   "ja": "CSV の 1 行目 (ヘッダー) が空です。",
   "zh": "CSV 的第一行 (表头) 为空。"
  },
  "Claude 가 요청을 거부했습니다(stop_reason=refusal).": {
   "en": "Claude refused the request (stop_reason=refusal).",
   "es": "Claude rechazó la solicitud (stop_reason=refusal).",
   "ja": "Claude がリクエストを拒否しました (stop_reason=refusal)。",
   "zh": "Claude 拒绝了该请求 (stop_reason=refusal)。"
  },
  "Claude 응답에서 청크를 만들지 못했습니다.": {
   "en": "Could not create chunks from the Claude response.",
   "es": "No se pudieron crear fragmentos a partir de la respuesta de Claude.",
   "ja": "Claude の応答からチャンクを作成できませんでした。",
   "zh": "无法从 Claude 的响应中生成分块。"
  },
  "Client Secret 을 비우면 PKCE(S256) 로 연결합니다.": {
   "en": "If Client Secret is left empty, the connection uses PKCE (S256).",
   "es": "Si se deja vacío el Client Secret, se conecta con PKCE (S256).",
   "ja": "Client Secret を空にすると PKCE(S256)で接続します。",
   "zh": "Client Secret 留空时将使用 PKCE(S256)连接。"
  },
  "Content-Type 이 application/json 이 아닙니다.": {
   "en": "Content-Type is not application/json.",
   "es": "Content-Type no es application/json.",
   "ja": "Content-Type が application/json ではありません。",
   "zh": "Content-Type 不是 application/json。"
  },
  "DATASET_SERVICE_URL 이 설정되지 않았습니다.": {
   "en": "DATASET_SERVICE_URL is not set.",
   "es": "DATASET_SERVICE_URL no está configurada.",
   "ja": "DATASET_SERVICE_URL が設定されていません。",
   "zh": "未设置 DATASET_SERVICE_URL。"
  },
  "DB 비밀번호가 필요합니다. 비밀번호를 입력해 주세요.": {
   "en": "A DB password is required. Please enter a password.",
   "es": "Se requiere la contraseña de la base de datos. Introduzca una contraseña.",
   "ja": "DB パスワードが必要です。パスワードを入力してください。",
   "zh": "需要 DB 密码。请输入密码。"
  },
  "DEPLOY_ENGINE 이 argocd 가 아닙니다 — 실제 배포가 없습니다.": {
   "en": "DEPLOY_ENGINE is not argocd — there is no actual deployment.",
   "es": "DEPLOY_ENGINE no es argocd — no hay un despliegue real.",
   "ja": "DEPLOY_ENGINE が argocd ではありません — 実際のデプロイがありません。",
   "zh": "DEPLOY_ENGINE 不是 argocd — 没有实际部署。"
  },
  "DEPLOY_ENGINE 이 gitops 가 아닙니다 — ConfigMap 을 gitops 로 바꾸고 재시작한 뒤 이관하세요.": {
   "en": "DEPLOY_ENGINE is not gitops — change the ConfigMap to gitops, restart, and then migrate.",
   "es": "DEPLOY_ENGINE no es gitops — cambie el ConfigMap a gitops, reinicie y luego migre.",
   "ja": "DEPLOY_ENGINE が gitops ではありません — ConfigMap を gitops に変更して再起動してから移行してください。",
   "zh": "DEPLOY_ENGINE 不是 gitops — 请将 ConfigMap 改为 gitops 并重启后再迁移。"
  },
  "DEPLOY_MANAGEMENT_URL 이 설정되어 있지 않습니다.": {
   "en": "DEPLOY_MANAGEMENT_URL is not set.",
   "es": "DEPLOY_MANAGEMENT_URL no está configurada.",
   "ja": "DEPLOY_MANAGEMENT_URL が設定されていません。",
   "zh": "未设置 DEPLOY_MANAGEMENT_URL。"
  },
  "DEVELOPMENT_SERVICE_URL 이 설정되어 있지 않습니다.": {
   "en": "DEVELOPMENT_SERVICE_URL is not set.",
   "es": "DEVELOPMENT_SERVICE_URL no está configurada.",
   "ja": "DEVELOPMENT_SERVICE_URL が設定されていません。",
   "zh": "未设置 DEVELOPMENT_SERVICE_URL。"
  },
  "GITEA_ADMIN_USER/PASSWORD 가 설정되어 있지 않습니다.": {
   "en": "GITEA_ADMIN_USER/PASSWORD is not set.",
   "es": "GITEA_ADMIN_USER/PASSWORD no está configurado.",
   "ja": "GITEA_ADMIN_USER/PASSWORD が設定されていません。",
   "zh": "未设置 GITEA_ADMIN_USER/PASSWORD。"
  },
  "GPU 사용률 수집기가 없어 최소 복제 수로 고정": {
   "en": "No GPU utilization collector, so fixed at the minimum replica count",
   "es": "No hay recolector de uso de GPU, por lo que se fija en el número mínimo de réplicas",
   "ja": "GPU 使用率の収集器がないため最小レプリカ数に固定",
   "zh": "没有 GPU 使用率采集器，固定为最小副本数"
  },
  "Gitea 계정이 연결되지 않아 템플릿 저장소를 만들 수 없습니다.": {
   "en": "The template repository cannot be created because no Gitea account is linked.",
   "es": "No se puede crear el repositorio de plantilla porque no hay una cuenta de Gitea vinculada.",
   "ja": "Gitea アカウントが連携されていないため、テンプレートリポジトリを作成できません。",
   "zh": "未关联 Gitea 账户,无法创建模板仓库。"
  },
  "Gitea 에 연결할 수 없습니다.": {
   "en": "Cannot connect to Gitea.",
   "es": "No se puede conectar con Gitea.",
   "ja": "Gitea に接続できません。",
   "zh": "无法连接到 Gitea。"
  },
  "Gitea 연동 설정(GITEA_URL·GITEA_TOKEN·TEMPLATE_REPO_OWNER)이 없습니다.": {
   "en": "The Gitea integration settings (GITEA_URL·GITEA_TOKEN·TEMPLATE_REPO_OWNER) are missing.",
   "es": "Faltan los ajustes de integración con Gitea (GITEA_URL·GITEA_TOKEN·TEMPLATE_REPO_OWNER).",
   "ja": "Gitea 連携設定 (GITEA_URL·GITEA_TOKEN·TEMPLATE_REPO_OWNER) がありません。",
   "zh": "缺少 Gitea 集成设置 (GITEA_URL·GITEA_TOKEN·TEMPLATE_REPO_OWNER)。"
  },
  "Gitea 연동이 꺼져 있습니다(GITEA_URL · GITEA_TOKEN).": {
   "en": "The Gitea integration is turned off (GITEA_URL · GITEA_TOKEN).",
   "es": "La integración con Gitea está desactivada (GITEA_URL · GITEA_TOKEN).",
   "ja": "Gitea 連携がオフになっています (GITEA_URL · GITEA_TOKEN)。",
   "zh": "Gitea 集成已关闭 (GITEA_URL · GITEA_TOKEN)。"
  },
  "Gitea 연동이 꺼져 있습니다.": {
   "en": "The Gitea integration is turned off.",
   "es": "La integración con Gitea está desactivada.",
   "ja": "Gitea 連携がオフになっています。",
   "zh": "Gitea 集成已关闭。"
  },
  "Gitea 연동이 꺼져 있어 소스 저장소가 없습니다.": {
   "en": "There is no source repository because the Gitea integration is turned off.",
   "es": "No hay repositorio de código fuente porque la integración con Gitea está desactivada.",
   "ja": "Gitea 連携がオフのため、ソースリポジトリがありません。",
   "zh": "由于 Gitea 集成已关闭,没有源代码仓库。"
  },
  "Gitea 연동이 꺼져 있어 실행 토큰을 만들 수 없습니다.": {
   "en": "A run token cannot be created because the Gitea integration is turned off.",
   "es": "No se puede crear el token de ejecución porque la integración con Gitea está desactivada.",
   "ja": "Gitea 連携がオフのため、実行トークンを作成できません。",
   "zh": "由于 Gitea 集成已关闭,无法创建运行令牌。"
  },
  "Gitea 연동이 설정되지 않아 git 스냅샷을 만들 수 없습니다.": {
   "en": "A git snapshot cannot be created because the Gitea integration is not configured.",
   "es": "No se puede crear la instantánea de git porque la integración con Gitea no está configurada.",
   "ja": "Gitea 連携が設定されていないため、git スナップショットを作成できません。",
   "zh": "由于未配置 Gitea 集成,无法创建 git 快照。"
  },
  "Gitea 연동이 설정되지 않았습니다.": {
   "en": "The Gitea integration is not configured.",
   "es": "La integración con Gitea no está configurada.",
   "ja": "Gitea 連携が設定されていません。",
   "zh": "未配置 Gitea 集成。"
  },
  "Gitea 연동이 이 환경에서는 꺼져 있습니다.": {
   "en": "The Gitea integration is turned off in this environment.",
   "es": "La integración con Gitea está desactivada en este entorno.",
   "ja": "この環境では Gitea 連携がオフになっています。",
   "zh": "此环境中 Gitea 集成已关闭。"
  },
  "Google 은 이메일을 검증해 주므로 플랫폼 계정 매칭에 그대로 쓸 수 있습니다.": {
   "en": "Google verifies email addresses, so they can be used as-is for platform account matching.",
   "es": "Google verifica el correo electrónico, por lo que puede usarse tal cual para vincular cuentas de la plataforma.",
   "ja": "Google はメールアドレスを検証してくれるため、プラットフォームアカウントの照合にそのまま使えます。",
   "zh": "Google 会验证邮箱，因此可直接用于平台账号匹配。"
  },
  "Harbor 에 그 이미지가 없습니다.": {
   "en": "That image does not exist in Harbor.",
   "es": "Esa imagen no existe en Harbor.",
   "ja": "その画像は Harbor にありません。",
   "zh": "Harbor 中没有该镜像。"
  },
  "Harbor 이미지가 아니라 스캔을 요청할 수 없습니다.": {
   "en": "A scan cannot be requested because this is not a Harbor image.",
   "es": "No se puede solicitar un análisis porque no es una imagen de Harbor.",
   "ja": "Harbor イメージではないため、スキャンを要求できません。",
   "zh": "该镜像不是 Harbor 镜像,无法请求扫描。"
  },
  "IAM 서비스 클라이언트 자격이 없습니다(IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET).": {
   "en": "IAM service client credentials are not configured (IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET).",
   "es": "No hay credenciales de cliente de servicio de IAM (IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET).",
   "ja": "IAM サービスクライアントの資格情報がありません (IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET)。",
   "zh": "缺少 IAM 服务客户端凭据 (IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET)。"
  },
  "IAM 서비스 토큰을 받지 못해 tool-service 에 인증할 수 없습니다.": {
   "en": "Cannot authenticate with tool-service because an IAM service token could not be obtained.",
   "es": "No se puede autenticar con tool-service porque no se pudo obtener un token de servicio de IAM.",
   "ja": "IAM サービストークンを取得できないため、tool-service に認証できません。",
   "zh": "未能获取 IAM 服务令牌,无法向 tool-service 认证。"
  },
  "IAM 서비스 토큰을 받지 못해 배포 관리에 인증할 수 없습니다.": {
   "en": "Cannot authenticate with Deploy Management because an IAM service token could not be obtained.",
   "es": "No se puede autenticar con la gestión de despliegues porque no se pudo obtener un token de servicio de IAM.",
   "ja": "IAM サービストークンを取得できないため、デプロイ管理に認証できません。",
   "zh": "未能获取 IAM 服务令牌,无法向部署管理认证。"
  },
  "IAM 서비스 토큰을 받지 못해 클러스터 관리 서비스에 인증할 수 없습니다.": {
   "en": "Cannot authenticate with the cluster management service because an IAM service token could not be obtained.",
   "es": "No se puede autenticar con el servicio de gestión de clústeres porque no se pudo obtener un token de servicio de IAM.",
   "ja": "IAM サービストークンを取得できないため、クラスター管理サービスに認証できません。",
   "zh": "未能获取 IAM 服务令牌,无法向集群管理服务认证。"
  },
  "IAM 서비스 토큰을 받지 못해 클러스터 접속 정보를 가져올 수 없습니다.": {
   "en": "Cluster access information cannot be retrieved because an IAM service token could not be obtained.",
   "es": "No se puede obtener la información de acceso al clúster porque no se pudo obtener un token de servicio de IAM.",
   "ja": "IAM サービストークンを取得できないため、クラスター接続情報を取得できません。",
   "zh": "未能获取 IAM 服务令牌,无法获取集群访问信息。"
  },
  "IAM 에서 서비스 토큰을 받지 못했습니다.": {
   "en": "Could not obtain a service token from IAM.",
   "es": "No se pudo obtener un token de servicio de IAM.",
   "ja": "IAM からサービストークンを取得できませんでした。",
   "zh": "未能从 IAM 获取服务令牌。"
  },
  "IAM 에서 소유자 위임 토큰을 받지 못했습니다(IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET 확인).": {
   "en": "Could not obtain an owner delegation token from IAM (check IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET).",
   "es": "No se pudo obtener de IAM un token delegado del propietario (compruebe IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET).",
   "ja": "IAM から所有者の委任トークンを取得できませんでした (IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET を確認)。",
   "zh": "未能从 IAM 获取所有者委托令牌 (请检查 IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET)。"
  },
  "IAM 에서 신청자 위임 토큰을 받지 못했습니다(IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET 확인).": {
   "en": "Could not obtain a requester delegation token from IAM (check IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET).",
   "es": "No se pudo obtener de IAM un token delegado del solicitante (compruebe IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET).",
   "ja": "IAM から申請者の委任トークンを取得できませんでした (IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET を確認)。",
   "zh": "未能从 IAM 获取申请人委托令牌 (请检查 IAM_TOKEN_URL · IAM_CLIENT_ID · IAM_CLIENT_SECRET)。"
  },
  "IAM 에서 실행기 토큰을 받지 못했습니다.": {
   "en": "The runner token could not be obtained from IAM.",
   "es": "No se pudo obtener el token del ejecutor desde IAM.",
   "ja": "IAM から実行器トークンを取得できませんでした。",
   "zh": "未能从 IAM 获取执行器令牌。"
  },
  "IAM 에서 요청자 위임 토큰을 받지 못했습니다.": {
   "en": "The requester's delegated token could not be obtained from IAM.",
   "es": "No se pudo obtener el token delegado del solicitante desde IAM.",
   "ja": "IAM から依頼者の委任トークンを取得できませんでした。",
   "zh": "未能从 IAM 获取请求者的委托令牌。"
  },
  "ID 토큰 nonce 가 일치하지 않습니다.": {
   "en": "The ID token nonce does not match.",
   "es": "El nonce del token de ID no coincide.",
   "ja": "ID トークンの nonce が一致しません。",
   "zh": "ID 令牌的 nonce 不匹配。"
  },
  "ID 토큰 서명 키를 찾지 못했습니다.": {
   "en": "Could not find the ID token signing key.",
   "es": "No se encontró la clave de firma del token de ID.",
   "ja": "ID トークンの署名キーが見つかりませんでした。",
   "zh": "未找到 ID 令牌签名密钥。"
  },
  "IdP 첫 로그인 — 같은 이메일의 계정에 자동 연결": {
   "en": "First IdP login — automatically linked to the account with the same email",
   "es": "Primer inicio de sesión con IdP — vinculado automáticamente a la cuenta con el mismo correo electrónico",
   "ja": "IdP 初回ログイン — 同じメールアドレスのアカウントに自動連携",
   "zh": "首次通过 IdP 登录 — 自动关联到相同邮箱的账户"
  },
  "Identity Provider 가 없습니다.": {
   "en": "There is no Identity Provider.",
   "es": "No hay ningún Identity Provider.",
   "ja": "Identity Provider がありません。",
   "zh": "没有 Identity Provider。"
  },
  "JSON 객체 본문이 필요합니다.": {
   "en": "A JSON object body is required.",
   "es": "Se requiere un cuerpo con un objeto JSON.",
   "ja": "JSON オブジェクトの本文が必要です。",
   "zh": "需要 JSON 对象请求体。"
  },
  "JSON 객체여야 합니다.": {
   "en": "Must be a JSON object.",
   "es": "Debe ser un objeto JSON.",
   "ja": "JSON オブジェクトである必要があります。",
   "zh": "必须是 JSON 对象。"
  },
  "JSON 배열 본문이 필요합니다.": {
   "en": "A JSON array body is required.",
   "es": "Se requiere un cuerpo con una matriz JSON.",
   "ja": "JSON 配列の本文が必要です。",
   "zh": "需要 JSON 数组请求体。"
  },
  "JSON 본문이 필요합니다.": {
   "en": "A JSON body is required.",
   "es": "Se requiere un cuerpo JSON.",
   "ja": "JSON 本文が必要です。",
   "zh": "需要 JSON 请求体。"
  },
  "JWKS url 또는 loader 가 필요합니다.": {
   "en": "A JWKS url or loader is required.",
   "es": "Se requiere una url de JWKS o un loader.",
   "ja": "JWKS の url または loader が必要です。",
   "zh": "需要 JWKS url 或 loader。"
  },
  "JWT_SECRET 이 설정되지 않아 토큰을 발급할 수 없습니다.": {
   "en": "A token cannot be issued because JWT_SECRET is not set.",
   "es": "No se puede emitir el token porque JWT_SECRET no está configurado.",
   "ja": "JWT_SECRET が設定されていないため、トークンを発行できません。",
   "zh": "未设置 JWT_SECRET,无法签发令牌。"
  },
  "JWT_SECRET 이 없어 IdP 시크릿을 암호화할 수 없습니다.": {
   "en": "The IdP secret cannot be encrypted because JWT_SECRET is missing.",
   "es": "No se puede cifrar el secreto del IdP porque falta JWT_SECRET.",
   "ja": "JWT_SECRET がないため、IdP シークレットを暗号化できません。",
   "zh": "缺少 JWT_SECRET,无法加密 IdP 密钥。"
  },
  "K8S_API_URL 이 없습니다.": {
   "en": "K8S_API_URL is missing.",
   "es": "Falta K8S_API_URL.",
   "ja": "K8S_API_URL がありません。",
   "zh": "缺少 K8S_API_URL。"
  },
  "KONG_ADMIN_URL 이 설정되어 있지 않습니다.": {
   "en": "KONG_ADMIN_URL is not set.",
   "es": "KONG_ADMIN_URL no está configurada.",
   "ja": "KONG_ADMIN_URL が設定されていません。",
   "zh": "未设置 KONG_ADMIN_URL。"
  },
  "Kafka SASL 사용자 이름과 비밀번호가 필요합니다.": {
   "en": "A Kafka SASL username and password are required.",
   "es": "Se requieren el nombre de usuario y la contraseña de Kafka SASL.",
   "ja": "Kafka SASL のユーザー名とパスワードが必要です。",
   "zh": "需要 Kafka SASL 用户名和密码。"
  },
  "Kafka bootstrap 서버가 필요합니다.": {
   "en": "A Kafka bootstrap server is required.",
   "es": "Se requiere un servidor bootstrap de Kafka.",
   "ja": "Kafka bootstrap サーバーが必要です。",
   "zh": "需要 Kafka bootstrap 服务器。"
  },
  "Kafka 토픽이 필요합니다.": {
   "en": "A Kafka topic is required.",
   "es": "Se requiere un tema de Kafka.",
   "ja": "Kafka トピックが必要です。",
   "zh": "需要 Kafka 主题。"
  },
  "Keycloak 관리자 자격(KEYCLOAK_ADMIN_USER/PASSWORD)이 없습니다.": {
   "en": "Keycloak admin credentials (KEYCLOAK_ADMIN_USER/PASSWORD) are missing.",
   "es": "Faltan las credenciales de administrador de Keycloak (KEYCLOAK_ADMIN_USER/PASSWORD).",
   "ja": "Keycloak 管理者の認証情報 (KEYCLOAK_ADMIN_USER/PASSWORD) がありません。",
   "zh": "缺少 Keycloak 管理员凭据 (KEYCLOAK_ADMIN_USER/PASSWORD)。"
  },
  "Keycloak 사용자가 없습니다.": {
   "en": "There is no Keycloak user.",
   "es": "No hay ningún usuario de Keycloak.",
   "ja": "Keycloak ユーザーがいません。",
   "zh": "没有 Keycloak 用户。"
  },
  "Keycloak 회원 저장소를 쓰려면 SSO_SERVICE_URL 이 필요합니다.": {
   "en": "SSO_SERVICE_URL is required to use the Keycloak member store.",
   "es": "Se requiere SSO_SERVICE_URL para usar el almacén de miembros de Keycloak.",
   "ja": "Keycloak 会員ストアを使用するには SSO_SERVICE_URL が必要です。",
   "zh": "使用 Keycloak 会员存储需要 SSO_SERVICE_URL。"
  },
  "Kong Admin API 에 연결할 수 없습니다.": {
   "en": "Cannot connect to the Kong Admin API.",
   "es": "No se puede conectar con la API de administración de Kong.",
   "ja": "Kong Admin API に接続できません。",
   "zh": "无法连接到 Kong Admin API。"
  },
  "LABEL_STUDIO_TOKEN 이 설정되지 않았습니다.": {
   "en": "LABEL_STUDIO_TOKEN is not set.",
   "es": "LABEL_STUDIO_TOKEN no está configurado.",
   "ja": "LABEL_STUDIO_TOKEN が設定されていません。",
   "zh": "未设置 LABEL_STUDIO_TOKEN。"
  },
  "Label Studio 진입 키가 설정되지 않았습니다.": {
   "en": "The Label Studio entry key is not set.",
   "es": "La clave de acceso de Label Studio no está configurada.",
   "ja": "Label Studio のエントリーキーが設定されていません。",
   "zh": "未设置 Label Studio 入口密钥。"
  },
  "MCP 서버 응답을 JSON 으로 해석할 수 없습니다.": {
   "en": "Cannot parse the MCP server response as JSON.",
   "es": "No se puede interpretar la respuesta del servidor MCP como JSON.",
   "ja": "MCP サーバーの応答を JSON として解釈できません。",
   "zh": "无法将 MCP 服务器响应解析为 JSON。"
  },
  "MCP 서버 주소가 없는 카탈로그입니다.": {
   "en": "This catalog has no MCP server address.",
   "es": "Este catálogo no tiene dirección de servidor MCP.",
   "ja": "MCP サーバーアドレスがないカタログです。",
   "zh": "该目录没有 MCP 服务器地址。"
  },
  "MCP 서버 주소는 http(s):// 로 시작하는 절대 URL 이어야 합니다.": {
   "en": "The MCP server address must be an absolute URL starting with http(s)://.",
   "es": "La dirección del servidor MCP debe ser una URL absoluta que empiece por http(s)://.",
   "ja": "MCP サーバーのアドレスは http(s):// で始まる絶対 URL である必要があります。",
   "zh": "MCP 服务器地址必须是以 http(s):// 开头的绝对 URL。"
  },
  "MCP 서버 카탈로그가 아닙니다.": {
   "en": "This is not an MCP server catalog.",
   "es": "No es un catálogo de servidores MCP.",
   "ja": "MCP サーバーカタログではありません。",
   "zh": "这不是 MCP 服务器目录。"
  },
  "MODEL_SERVING_URL 이 설정되지 않았습니다.": {
   "en": "MODEL_SERVING_URL is not set.",
   "es": "MODEL_SERVING_URL no está configurada.",
   "ja": "MODEL_SERVING_URL が設定されていません。",
   "zh": "未设置 MODEL_SERVING_URL。"
  },
  "OnCloud AI 지식 원문 파일 보관소 (자동 생성)": {
   "en": "OnCloud AI knowledge source file storage (auto-generated)",
   "es": "Almacén de archivos originales de conocimiento de OnCloud AI (generado automáticamente)",
   "ja": "OnCloud AI ナレッジ原本ファイル保管庫 (自動生成)",
   "zh": "OnCloud AI 知识原文文件存储库 (自动生成)"
  },
  "Opaque 가 아니거나 immutable 인 Secret 아이템은 값을 변경할 수 없습니다.": {
   "en": "Values cannot be changed for Secret items that are not Opaque or are immutable.",
   "es": "No se pueden modificar los valores de elementos Secret que no sean Opaque o que sean immutable.",
   "ja": "Opaque ではない、または immutable の Secret アイテムは値を変更できません。",
   "zh": "非 Opaque 或 immutable 的 Secret 项无法修改其值。"
  },
  "OpenAPI 도구 이름은 'openapi:<METHOD> <path>' 형식이어야 합니다.": {
   "en": "An OpenAPI tool name must be in the format 'openapi:<METHOD> <path>'.",
   "es": "El nombre de una herramienta OpenAPI debe tener el formato 'openapi:<METHOD> <path>'.",
   "ja": "OpenAPI ツール名は 'openapi:<METHOD> <path>' の形式である必要があります。",
   "zh": "OpenAPI 工具名称必须采用 'openapi:<METHOD> <path>' 格式。"
  },
  "PDF 에서 텍스트를 추출하지 못했습니다(스캔본일 수 있습니다).": {
   "en": "Could not extract text from the PDF (it may be a scanned copy).",
   "es": "No se pudo extraer texto del PDF (puede ser una copia escaneada).",
   "ja": "PDF からテキストを抽出できませんでした (スキャン版の可能性があります)。",
   "zh": "无法从 PDF 中提取文本 (可能是扫描件)。"
  },
  "PDF 파일만 업로드할 수 있습니다.": {
   "en": "Only PDF files can be uploaded.",
   "es": "Solo se pueden subir archivos PDF.",
   "ja": "PDF ファイルのみアップロードできます。",
   "zh": "只能上传 PDF 文件。"
  },
  "PNG · JPEG · WebP · SVG 이미지만 올릴 수 있습니다.": {
   "en": "Only PNG · JPEG · WebP · SVG images can be uploaded.",
   "es": "Solo se pueden subir imágenes PNG · JPEG · WebP · SVG.",
   "ja": "PNG · JPEG · WebP · SVG 画像のみアップロードできます。",
   "zh": "只能上传 PNG · JPEG · WebP · SVG 图片。"
  },
  "PR 생성": {
   "en": "Create PR",
   "es": "Crear PR",
   "ja": "PR を作成",
   "zh": "创建 PR"
  },
  "PR 을 병합할 수 없습니다(충돌) — 저장소에서 직접 해결하세요.": {
   "en": "The PR cannot be merged (conflict) — resolve it directly in the repository.",
   "es": "No se puede fusionar el PR (conflicto): resuélvalo directamente en el repositorio.",
   "ja": "PR をマージできません (競合) — リポジトリで直接解決してください。",
   "zh": "无法合并 PR (存在冲突) — 请在仓库中直接解决。"
  },
  "PROMETHEUS_URL 이 설정되지 않았습니다.": {
   "en": "PROMETHEUS_URL is not set.",
   "es": "PROMETHEUS_URL no está configurada.",
   "ja": "PROMETHEUS_URL が設定されていません。",
   "zh": "未设置 PROMETHEUS_URL。"
  },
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
  "Pod 목록을 읽지 못했습니다.": {
   "en": "Could not read the Pod list.",
   "es": "No se pudo leer la lista de Pods.",
   "ja": "Pod 一覧を読み取れませんでした。",
   "zh": "无法读取 Pod 列表。"
  },
  "Pod 에 접속하지 못했습니다.": {
   "en": "Could not connect to the Pod.",
   "es": "No se pudo conectar con el Pod.",
   "ja": "Pod に接続できませんでした。",
   "zh": "无法连接到 Pod。"
  },
  "RAG 품질 평가는 지식이 연결된 에이전트를 대상으로 합니다.": {
   "en": "RAG quality evaluation targets agents that have knowledge connected.",
   "es": "La evaluación de calidad RAG se aplica a agentes con conocimiento conectado.",
   "ja": "RAG 品質評価は、ナレッジが接続されたエージェントが対象です。",
   "zh": "RAG 质量评估针对已关联知识的智能体。"
  },
  "RAG 품질 평가는 판정 서빙(judgeServingId)이 필요합니다.": {
   "en": "RAG quality evaluation requires a judge serving (judgeServingId).",
   "es": "La evaluación de calidad RAG requiere un serving de evaluación (judgeServingId).",
   "ja": "RAG 品質評価には判定用サービング (judgeServingId) が必要です。",
   "zh": "RAG 质量评估需要评判服务 (judgeServingId)。"
  },
  "RAG 품질 평가는 판정 서빙이 필요합니다.": {
   "en": "RAG quality evaluation requires a judge serving.",
   "es": "La evaluación de calidad RAG requiere un serving de evaluación.",
   "ja": "RAG 品質評価には判定用サービングが必要です。",
   "zh": "RAG 质量评估需要评判服务。"
  },
  "README 가 너무 큽니다(200KB 상한).": {
   "en": "The README is too large (200KB limit).",
   "es": "El README es demasiado grande (límite de 200 KB).",
   "ja": "README が大きすぎます (上限 200KB)。",
   "zh": "README 过大 (上限 200KB)。"
  },
  "Role 을 등록·수정(이름·설명)·삭제할 수 있다.": {
   "en": "Can register, edit (name, description), and delete Roles.",
   "es": "Permite registrar, editar (nombre y descripción) y eliminar Roles.",
   "ja": "Role の登録・編集 (名前・説明)・削除ができます。",
   "zh": "可以创建、修改 (名称、描述) 和删除 Role。"
  },
  "SFTP Secret 이 없습니다. SFTP 를 다시 활성화하세요.": {
   "en": "There is no SFTP Secret. Please enable SFTP again.",
   "es": "No hay Secret de SFTP. Vuelva a activar SFTP.",
   "ja": "SFTP Secret がありません。SFTP を再度有効にしてください。",
   "zh": "没有 SFTP Secret。请重新启用 SFTP。"
  },
  "SFTP 가 활성화되지 않은 볼륨의 파일에는 접근할 수 없습니다.": {
   "en": "Files on volumes where SFTP is not enabled cannot be accessed.",
   "es": "No se puede acceder a los archivos de volúmenes que no tienen SFTP activado.",
   "ja": "SFTP が有効になっていないボリュームのファイルにはアクセスできません。",
   "zh": "无法访问未启用 SFTP 的卷中的文件。"
  },
  "SFTP 비밀번호가 필요합니다. 비밀번호를 입력해 주세요.": {
   "en": "An SFTP password is required. Please enter a password.",
   "es": "Se requiere la contraseña de SFTP. Introduzca una contraseña.",
   "ja": "SFTP パスワードが必要です。パスワードを入力してください。",
   "zh": "需要 SFTP 密码。请输入密码。"
  },
  "SFTP 인증에 실패했습니다 — 계정/비밀번호를 확인하세요.": {
   "en": "SFTP authentication failed — check the account/password.",
   "es": "Falló la autenticación SFTP: compruebe la cuenta y la contraseña.",
   "ja": "SFTP 認証に失敗しました — アカウント/パスワードを確認してください。",
   "zh": "SFTP 认证失败 — 请检查账户/密码。"
  },
  "SFTP 채널을 열지 못했습니다.": {
   "en": "Could not open the SFTP channel.",
   "es": "No se pudo abrir el canal SFTP.",
   "ja": "SFTP チャネルを開けませんでした。",
   "zh": "无法打开 SFTP 通道。"
  },
  "SSO 가 꺼져 있습니다.": {
   "en": "SSO is turned off.",
   "es": "SSO está desactivado.",
   "ja": "SSO がオフになっています。",
   "zh": "SSO 已关闭。"
  },
  "SSO 로그인 이력을 조회할 수 있다.": {
   "en": "Can view the SSO login history.",
   "es": "Permite consultar el historial de inicios de sesión SSO.",
   "ja": "SSO ログイン履歴を照会できます。",
   "zh": "可以查看 SSO 登录记录。"
  },
  "SSO 정책·연결 상태를 조회/변경하고 Realm·사용자 동기화를 실행할 수 있다.": {
   "en": "Can view/change SSO policy and connection status, and run Realm and user synchronization.",
   "es": "Permite consultar/modificar la política y el estado de conexión de SSO, y ejecutar la sincronización de Realm y usuarios.",
   "ja": "SSO ポリシー・接続状態の照会/変更、および Realm・ユーザー同期の実行ができます。",
   "zh": "可以查看/修改 SSO 策略和连接状态,并执行 Realm 和用户同步。"
  },
  "SVG 는 UTF-8 텍스트여야 합니다.": {
   "en": "The SVG must be UTF-8 text.",
   "es": "El SVG debe ser texto UTF-8.",
   "ja": "SVG は UTF-8 テキストである必要があります。",
   "zh": "SVG 必须是 UTF-8 文本。"
  },
  "Secret 없음": {
   "en": "No Secret",
   "es": "Sin Secret",
   "ja": "Secret なし",
   "zh": "无 Secret"
  },
  "Secret 확인 불가": {
   "en": "Secret cannot be checked",
   "es": "No se puede comprobar el Secret",
   "ja": "Secret を確認できません",
   "zh": "无法确认 Secret"
  },
  "ServiceAccount 토큰이 없습니다(클러스터 밖에서 실행 중).": {
   "en": "There is no ServiceAccount token (running outside the cluster).",
   "es": "No hay token de ServiceAccount (se está ejecutando fuera del clúster).",
   "ja": "ServiceAccount トークンがありません (クラスター外で実行中)。",
   "zh": "没有 ServiceAccount 令牌 (正在集群外运行)。"
  },
  "Storage 쿼터 정보를 확인할 수 없어 생성을 진행할 수 없습니다.": {
   "en": "Creation cannot proceed because the Storage quota information could not be checked.",
   "es": "No se puede continuar con la creación porque no se pudo comprobar la información de la cuota de Storage.",
   "ja": "Storage クォータ情報を確認できないため、作成を続行できません。",
   "zh": "无法确认 Storage 配额信息,无法继续创建。"
  },
  "TOOL_SERVICE_URL 이 설정되어 있지 않습니다.": {
   "en": "TOOL_SERVICE_URL is not set.",
   "es": "TOOL_SERVICE_URL no está configurada.",
   "ja": "TOOL_SERVICE_URL が設定されていません。",
   "zh": "未设置 TOOL_SERVICE_URL。"
  },
  "TRAINING_SERVICE_URL 이 설정되지 않아 학습 잡을 실행할 수 없습니다.": {
   "en": "The training job cannot be run because TRAINING_SERVICE_URL is not set.",
   "es": "No se puede ejecutar el trabajo de entrenamiento porque TRAINING_SERVICE_URL no está configurada.",
   "ja": "TRAINING_SERVICE_URL が設定されていないため、学習ジョブを実行できません。",
   "zh": "未设置 TRAINING_SERVICE_URL,无法运行训练任务。"
  },
  "TensorBoard 뷰어가 이 환경에서는 비활성화되어 있습니다.": {
   "en": "The TensorBoard viewer is disabled in this environment.",
   "es": "El visor de TensorBoard está desactivado en este entorno.",
   "ja": "この環境では TensorBoard ビューアーが無効になっています。",
   "zh": "此环境中已禁用 TensorBoard 查看器。"
  },
  "URL 은 http:// 또는 https:// 로 시작해야 합니다.": {
   "en": "The URL must start with http:// or https://.",
   "es": "La URL debe empezar por http:// o https://.",
   "ja": "URL は http:// または https:// で始まる必要があります。",
   "zh": "URL 必须以 http:// 或 https:// 开头。"
  },
  "VOLUME_SERVICE_URL 이 설정되지 않았습니다.": {
   "en": "VOLUME_SERVICE_URL is not set.",
   "es": "VOLUME_SERVICE_URL no está configurada.",
   "ja": "VOLUME_SERVICE_URL が設定されていません。",
   "zh": "未设置 VOLUME_SERVICE_URL。"
  },
  "WORKFLOW_SERVICE_URL 이 설정되지 않았습니다.": {
   "en": "WORKFLOW_SERVICE_URL is not set.",
   "es": "WORKFLOW_SERVICE_URL no está configurada.",
   "ja": "WORKFLOW_SERVICE_URL が設定されていません。",
   "zh": "未设置 WORKFLOW_SERVICE_URL。"
  },
  "X-Internal-Token 헤더가 필요합니다.": {
   "en": "The X-Internal-Token header is required.",
   "es": "Se requiere el encabezado X-Internal-Token.",
   "ja": "X-Internal-Token ヘッダーが必要です。",
   "zh": "需要 X-Internal-Token 请求头。"
  },
  "XAI 리포트를 찾을 수 없습니다.": {
   "en": "XAI report not found.",
   "es": "No se encontró el informe XAI.",
   "ja": "XAI レポートが見つかりません。",
   "zh": "未找到 XAI 报告。"
  },
  "YAML 의 kind/name/namespace 는 수정 대상과 같아야 합니다. 다른 이름으로 만들려면 추가를 쓰세요.": {
   "en": "The kind/name/namespace in the YAML must match the target being edited. To create one with a different name, use Add.",
   "es": "El kind/name/namespace del YAML debe coincidir con el objeto que se edita. Para crear uno con otro nombre, use Añadir.",
   "ja": "YAML の kind/name/namespace は編集対象と同じである必要があります。別の名前で作成するには追加を使用してください。",
   "zh": "YAML 中的 kind/name/namespace 必须与待修改的对象相同。若要以其他名称创建,请使用添加。"
  },
  "YAML 최상위는 오브젝트여야 합니다.": {
   "en": "The top level of the YAML must be an object.",
   "es": "El nivel superior del YAML debe ser un objeto.",
   "ja": "YAML の最上位はオブジェクトである必要があります。",
   "zh": "YAML 的顶层必须是对象。"
  },
  "a, b 실행 id 가 모두 필요합니다.": {
   "en": "Both a and b run ids are required.",
   "es": "Se requieren ambos ids de ejecución, a y b.",
   "ja": "a と b の実行 id が両方必要です。",
   "zh": "需要同时提供 a 和 b 两个运行 id。"
  },
  "accessPolicy 는 객체여야 합니다.": {
   "en": "accessPolicy must be an object.",
   "es": "accessPolicy debe ser un objeto.",
   "ja": "accessPolicy はオブジェクトである必要があります。",
   "zh": "accessPolicy 必须是对象。"
  },
  "accuracyCritical 은(는) accuracyWarning 이하여야 합니다.": {
   "en": "accuracyCritical must be less than or equal to accuracyWarning.",
   "es": "accuracyCritical debe ser menor o igual que accuracyWarning.",
   "ja": "accuracyCritical は accuracyWarning 以下である必要があります。",
   "zh": "accuracyCritical 必须小于或等于 accuracyWarning。"
  },
  "actor 는 객체여야 합니다.": {
   "en": "actor must be an object.",
   "es": "actor debe ser un objeto.",
   "ja": "actor はオブジェクトである必要があります。",
   "zh": "actor 必须是对象。"
  },
  "actor.kind 는 user · member · anonymous · system 중 하나입니다.": {
   "en": "actor.kind must be one of user · member · anonymous · system.",
   "es": "actor.kind debe ser uno de user · member · anonymous · system.",
   "ja": "actor.kind は user · member · anonymous · system のいずれかです。",
   "zh": "actor.kind 必须是 user · member · anonymous · system 之一。"
  },
  "adapter 는 문자열이어야 합니다.": {
   "en": "adapter must be a string.",
   "es": "adapter debe ser una cadena de texto.",
   "ja": "adapter は文字列である必要があります。",
   "zh": "adapter 必须是字符串。"
  },
  "adminEmails 는 20개 이하의 이메일 목록입니다.": {
   "en": "adminEmails is a list of up to 20 email addresses.",
   "es": "adminEmails es una lista de hasta 20 correos electrónicos.",
   "ja": "adminEmails は 20 件以下のメールアドレスの一覧です。",
   "zh": "adminEmails 是最多 20 个邮箱的列表。"
  },
  "adminRoleId 가 올바르지 않습니다.": {
   "en": "adminRoleId is invalid.",
   "es": "adminRoleId no es válido.",
   "ja": "adminRoleId が正しくありません。",
   "zh": "adminRoleId 无效。"
  },
  "afterId 가 올바르지 않습니다.": {
   "en": "afterId is invalid.",
   "es": "afterId no es válido.",
   "ja": "afterId が正しくありません。",
   "zh": "afterId 无效。"
  },
  "agent.yaml 은 키: 값 모양이어야 합니다.": {
   "en": "agent.yaml must be in key: value form.",
   "es": "agent.yaml debe tener el formato clave: valor.",
   "ja": "agent.yaml は キー: 値 の形式である必要があります。",
   "zh": "agent.yaml 必须采用 键: 值 的形式。"
  },
  "agentId 가 필요합니다.": {
   "en": "agentId is required.",
   "es": "Se requiere agentId.",
   "ja": "agentId が必要です。",
   "zh": "需要 agentId。"
  },
  "agentType 은 chat 또는 job 이어야 합니다.": {
   "en": "agentType must be chat or job.",
   "es": "agentType debe ser chat o job.",
   "ja": "agentType は chat または job である必要があります。",
   "zh": "agentType 必须是 chat 或 job。"
  },
  "alertEnabled 는 true/false 여야 합니다.": {
   "en": "alertEnabled must be true/false.",
   "es": "alertEnabled debe ser true/false.",
   "ja": "alertEnabled は true/false である必要があります。",
   "zh": "alertEnabled 必须是 true/false。"
  },
  "alias 는 소문자·숫자·하이픈 2~50자여야 합니다.": {
   "en": "alias must be 2 to 50 characters of lowercase letters, digits, and hyphens.",
   "es": "alias debe tener de 2 a 50 caracteres entre minúsculas, números y guiones.",
   "ja": "alias は小文字・数字・ハイフンの 2~50 文字である必要があります。",
   "zh": "alias 必须是 2~50 个小写字母、数字或连字符。"
  },
  "allowed 는 true/false 여야 합니다.": {
   "en": "allowed must be true/false.",
   "es": "allowed debe ser true/false.",
   "ja": "allowed は true/false である必要があります。",
   "zh": "allowed 必须是 true/false。"
  },
  "allowedMethods 는 문자열 배열이어야 합니다.": {
   "en": "allowedMethods must be an array of strings.",
   "es": "allowedMethods debe ser una matriz de cadenas de texto.",
   "ja": "allowedMethods は文字列の配列である必要があります。",
   "zh": "allowedMethods 必须是字符串数组。"
  },
  "amount 값은 0 이상이어야 합니다.": {
   "en": "The amount value must be 0 or greater.",
   "es": "El valor de amount debe ser 0 o mayor.",
   "ja": "amount の値は 0 以上である必要があります。",
   "zh": "amount 的值必须大于或等于 0。"
  },
  "apiKey 가 필요합니다(본문 또는 X-API-Key 헤더).": {
   "en": "apiKey is required (in the body or the X-API-Key header).",
   "es": "Se requiere apiKey (en el cuerpo o en el encabezado X-API-Key).",
   "ja": "apiKey が必要です (本文または X-API-Key ヘッダー)。",
   "zh": "需要 apiKey (请求体或 X-API-Key 请求头)。"
  },
  "apiKeys 에 같은 id 가 두 번 있습니다.": {
   "en": "The same id appears twice in apiKeys.",
   "es": "El mismo id aparece dos veces en apiKeys.",
   "ja": "apiKeys に同じ id が 2 回あります。",
   "zh": "apiKeys 中有重复的 id。"
  },
  "applied 상태는 적용(apply)으로만 됩니다.": {
   "en": "The applied state can only be reached through apply.",
   "es": "El estado applied solo se alcanza mediante apply.",
   "ja": "applied 状態は適用 (apply) でのみ設定できます。",
   "zh": "applied 状态只能通过应用 (apply) 设置。"
  },
  "approve 는 true/false 여야 합니다.": {
   "en": "approve must be true/false.",
   "es": "approve debe ser true/false.",
   "ja": "approve は true/false である必要があります。",
   "zh": "approve 必须是 true/false。"
  },
  "arguments 는 객체여야 합니다.": {
   "en": "arguments must be an object.",
   "es": "arguments debe ser un objeto.",
   "ja": "arguments はオブジェクトである必要があります。",
   "zh": "arguments 必须是对象。"
  },
  "attachments 의 id 가 중복되었습니다.": {
   "en": "Duplicate ids in attachments.",
   "es": "Hay ids duplicados en attachments.",
   "ja": "attachments の id が重複しています。",
   "zh": "attachments 中的 id 重复。"
  },
  "attachments 필드는 배열이어야 합니다.": {
   "en": "The attachments field must be an array.",
   "es": "El campo attachments debe ser una matriz.",
   "ja": "attachments フィールドは配列である必要があります。",
   "zh": "attachments 字段必须是数组。"
  },
  "autoScaling 필드는 객체여야 합니다.": {
   "en": "The autoScaling field must be an object.",
   "es": "El campo autoScaling debe ser un objeto.",
   "ja": "autoScaling フィールドはオブジェクトである必要があります。",
   "zh": "autoScaling 字段必须是对象。"
  },
  "autoScaling.maxReplicas 는 minReplicas 이상이어야 합니다.": {
   "en": "autoScaling.maxReplicas must be greater than or equal to minReplicas.",
   "es": "autoScaling.maxReplicas debe ser mayor o igual que minReplicas.",
   "ja": "autoScaling.maxReplicas は minReplicas 以上である必要があります。",
   "zh": "autoScaling.maxReplicas 必须大于或等于 minReplicas。"
  },
  "avatarId 필드는 문자열이어야 합니다.": {
   "en": "The avatarId field must be a string.",
   "es": "El campo avatarId debe ser una cadena de texto.",
   "ja": "avatarId フィールドは文字列である必要があります。",
   "zh": "avatarId 字段必须是字符串。"
  },
  "away 필드는 불리언이어야 합니다.": {
   "en": "The away field must be a boolean.",
   "es": "El campo away debe ser un booleano.",
   "ja": "away フィールドはブール値である必要があります。",
   "zh": "away 字段必须是布尔值。"
  },
  "backendType 을 바꾸려면 새 유형의 targets 를 함께 보내야 합니다 (한 Route 는 한 backendType 만 가질 수 있습니다).": {
   "en": "To change backendType, you must also send targets of the new type (a Route can have only one backendType).",
   "es": "Para cambiar backendType, debe enviar también los targets del nuevo tipo (una Route solo puede tener un backendType).",
   "ja": "backendType を変更するには、新しいタイプの targets も一緒に送信する必要があります (1 つの Route は 1 つの backendType のみ持てます)。",
   "zh": "要更改 backendType,必须同时发送新类型的 targets (一个 Route 只能有一个 backendType)。"
  },
  "base 와 head 가 같습니다.": {
   "en": "base and head are the same.",
   "es": "base y head son iguales.",
   "ja": "base と head が同じです。",
   "zh": "base 和 head 相同。"
  },
  "base 와 head 브랜치가 필요합니다.": {
   "en": "base and head branches are required.",
   "es": "Se requieren las ramas base y head.",
   "ja": "base と head のブランチが必要です。",
   "zh": "需要 base 和 head 分支。"
  },
  "batch 워크플로우는 schedule 이 필요합니다.": {
   "en": "A batch workflow requires a schedule.",
   "es": "Un flujo de trabajo batch requiere schedule.",
   "ja": "batch ワークフローには schedule が必要です。",
   "zh": "batch 工作流需要 schedule。"
  },
  "boardId 는 변경할 수 없습니다(글 이동 없음).": {
   "en": "boardId cannot be changed (posts cannot be moved).",
   "es": "boardId no se puede cambiar (no se pueden mover publicaciones).",
   "ja": "boardId は変更できません (投稿の移動はできません)。",
   "zh": "boardId 无法修改 (不支持移动帖子)。"
  },
  "body 필드는 JSON 객체여야 합니다.": {
   "en": "The body field must be a JSON object.",
   "es": "El campo body debe ser un objeto JSON.",
   "ja": "body フィールドは JSON オブジェクトである必要があります。",
   "zh": "body 字段必须是 JSON 对象。"
  },
  "body 필드는 비어 있을 수 없습니다.": {
   "en": "The body field cannot be empty.",
   "es": "El campo body no puede estar vacío.",
   "ja": "body フィールドは空にできません。",
   "zh": "body 字段不能为空。"
  },
  "branch 는 필수입니다.": {
   "en": "branch is required.",
   "es": "branch es obligatorio.",
   "ja": "branch は必須です。",
   "zh": "branch 为必填项。"
  },
  "branch 이름이 올바르지 않습니다.": {
   "en": "The branch name is invalid.",
   "es": "El nombre de branch no es válido.",
   "ja": "branch 名が正しくありません。",
   "zh": "branch 名称无效。"
  },
  "budget.pricing 은 객체여야 합니다.": {
   "en": "budget.pricing must be an object.",
   "es": "budget.pricing debe ser un objeto.",
   "ja": "budget.pricing はオブジェクトである必要があります。",
   "zh": "budget.pricing 必须是对象。"
  },
  "budget.pricing.currency 는 영문 3~8자 통화 코드여야 합니다(예: KRW, USD).": {
   "en": "budget.pricing.currency must be a currency code of 3 to 8 letters (e.g. KRW, USD).",
   "es": "budget.pricing.currency debe ser un código de moneda de 3 a 8 letras (p. ej., KRW, USD).",
   "ja": "budget.pricing.currency は英字 3~8 文字の通貨コードである必要があります (例: KRW, USD)。",
   "zh": "budget.pricing.currency 必须是 3~8 个英文字母的货币代码 (例如 KRW、USD)。"
  },
  "buttonLabel 은 1~100자여야 합니다.": {
   "en": "buttonLabel must be 1 to 100 characters.",
   "es": "buttonLabel debe tener de 1 a 100 caracteres.",
   "ja": "buttonLabel は 1~100 文字である必要があります。",
   "zh": "buttonLabel 必须为 1~100 个字符。"
  },
  "cases 는 목록이어야 합니다.": {
   "en": "cases must be a list.",
   "es": "cases debe ser una lista.",
   "ja": "cases はリストである必要があります。",
   "zh": "cases 必须是列表。"
  },
  "catalogId 는 문자열이어야 합니다.": {
   "en": "catalogId must be a string.",
   "es": "catalogId debe ser una cadena de texto.",
   "ja": "catalogId は文字列である必要があります。",
   "zh": "catalogId 必须是字符串。"
  },
  "catalogs 항목은 {catalogId, tools} 입니다.": {
   "en": "A catalogs item is {catalogId, tools}.",
   "es": "Un elemento de catalogs es {catalogId, tools}.",
   "ja": "catalogs の項目は {catalogId, tools} です。",
   "zh": "catalogs 的每一项为 {catalogId, tools}。"
  },
  "channels 는 문자열 배열이어야 합니다.": {
   "en": "channels must be an array of strings.",
   "es": "channels debe ser una matriz de cadenas de texto.",
   "ja": "channels は文字列の配列である必要があります。",
   "zh": "channels 必须是字符串数组。"
  },
  "check 는 path 하나만 받습니다.": {
   "en": "check accepts only a single path.",
   "es": "check solo acepta un path.",
   "ja": "check は path を 1 つだけ受け付けます。",
   "zh": "check 只接受一个 path。"
  },
  "class_balance 는 min 또는 max 중 하나가 필요합니다.": {
   "en": "class_balance requires either min or max.",
   "es": "class_balance requiere min o max.",
   "ja": "class_balance には min または max のいずれかが必要です。",
   "zh": "class_balance 需要 min 或 max 其中之一。"
  },
  "class_balance 의 min 은 max 보다 클 수 없습니다.": {
   "en": "The min of class_balance cannot be greater than max.",
   "es": "El min de class_balance no puede ser mayor que max.",
   "ja": "class_balance の min は max より大きくできません。",
   "zh": "class_balance 的 min 不能大于 max。"
  },
  "clientId 가 필요합니다(300자 이하).": {
   "en": "clientId is required (300 characters or fewer).",
   "es": "Se requiere clientId (300 caracteres o menos).",
   "ja": "clientId が必要です (300 文字以下)。",
   "zh": "需要 clientId (不超过 300 个字符)。"
  },
  "clientId 가 필요합니다.": {
   "en": "clientId is required.",
   "es": "Se requiere clientId.",
   "ja": "clientId が必要です。",
   "zh": "需要 clientId。"
  },
  "clientSecret 은 500자 이하 문자열이어야 합니다.": {
   "en": "clientSecret must be a string of 500 characters or fewer.",
   "es": "clientSecret debe ser una cadena de 500 caracteres o menos.",
   "ja": "clientSecret は 500 文字以下の文字列である必要があります。",
   "zh": "clientSecret 必须是不超过 500 个字符的字符串。"
  },
  "clientSecret 이 필요합니다.": {
   "en": "clientSecret is required.",
   "es": "Se requiere clientSecret.",
   "ja": "clientSecret が必要です。",
   "zh": "需要 clientSecret。"
  },
  "client_id 가 올바르지 않습니다.": {
   "en": "client_id is invalid.",
   "es": "client_id no es válido.",
   "ja": "client_id が正しくありません。",
   "zh": "client_id 无效。"
  },
  "clusterId 가 너무 깁니다.": {
   "en": "clusterId is too long.",
   "es": "clusterId es demasiado largo.",
   "ja": "clusterId が長すぎます。",
   "zh": "clusterId 过长。"
  },
  "code · codeVerifier · redirectUri 가 필요합니다.": {
   "en": "code · codeVerifier · redirectUri are required.",
   "es": "Se requieren code · codeVerifier · redirectUri.",
   "ja": "code · codeVerifier · redirectUri が必要です。",
   "zh": "需要 code · codeVerifier · redirectUri。"
  },
  "code 와 state 가 필요합니다.": {
   "en": "code and state are required.",
   "es": "Se requieren code y state.",
   "ja": "code と state が必要です。",
   "zh": "需要 code 和 state。"
  },
  "collection 은 객체여야 합니다.": {
   "en": "collection must be an object.",
   "es": "collection debe ser un objeto.",
   "ja": "collection はオブジェクトである必要があります。",
   "zh": "collection 必须是对象。"
  },
  "config 가 필요합니다.": {
   "en": "config is required.",
   "es": "Se requiere config.",
   "ja": "config が必要です。",
   "zh": "需要 config。"
  },
  "config 는 객체여야 합니다.": {
   "en": "config must be an object.",
   "es": "config debe ser un objeto.",
   "ja": "config はオブジェクトである必要があります。",
   "zh": "config 必须是对象。"
  },
  "content 가 필요합니다.": {
   "en": "content is required.",
   "es": "Se requiere content.",
   "ja": "content が必要です。",
   "zh": "需要 content。"
  },
  "content 에서 청크를 만들 수 없습니다.": {
   "en": "Chunks cannot be created from content.",
   "es": "No se pueden crear fragmentos a partir de content.",
   "ja": "content からチャンクを作成できません。",
   "zh": "无法从 content 生成分块。"
  },
  "content 필드(문자열)가 필요합니다.": {
   "en": "The content field (string) is required.",
   "es": "Se requiere el campo content (cadena de texto).",
   "ja": "content フィールド (文字列) が必要です。",
   "zh": "需要 content 字段 (字符串)。"
  },
  "content 필드는 비어 있을 수 없습니다.": {
   "en": "The content field cannot be empty.",
   "es": "El campo content no puede estar vacío.",
   "ja": "content フィールドは空にできません。",
   "zh": "content 字段不能为空。"
  },
  "content(문자열)가 필요합니다.": {
   "en": "content (string) is required.",
   "es": "Se requiere content (cadena de texto).",
   "ja": "content (文字列) が必要です。",
   "zh": "需要 content (字符串)。"
  },
  "contentBase64 가 올바른 base64 가 아닙니다.": {
   "en": "contentBase64 is not valid base64.",
   "es": "contentBase64 no es un base64 válido.",
   "ja": "contentBase64 が正しい base64 ではありません。",
   "zh": "contentBase64 不是有效的 base64。"
  },
  "contentBase64 는 UTF-8 텍스트의 base64 여야 합니다.": {
   "en": "contentBase64 must be base64 of UTF-8 text.",
   "es": "contentBase64 debe ser el base64 de un texto UTF-8.",
   "ja": "contentBase64 は UTF-8 テキストの base64 である必要があります。",
   "zh": "contentBase64 必须是 UTF-8 文本的 base64。"
  },
  "contentBase64 필드가 필요합니다.": {
   "en": "The contentBase64 field is required.",
   "es": "Se requiere el campo contentBase64.",
   "ja": "contentBase64 フィールドが必要です。",
   "zh": "需要 contentBase64 字段。"
  },
  "contentType 이 올바르지 않습니다.": {
   "en": "contentType is invalid.",
   "es": "contentType no es válido.",
   "ja": "contentType が正しくありません。",
   "zh": "contentType 无效。"
  },
  "conversationId 와 userId 가 필요합니다.": {
   "en": "conversationId and userId are required.",
   "es": "Se requieren conversationId y userId.",
   "ja": "conversationId と userId が必要です。",
   "zh": "需要 conversationId 和 userId。"
  },
  "costStatementOptIn 또는 roleId 중 하나 이상을 지정해야 합니다.": {
   "en": "At least one of costStatementOptIn or roleId must be specified.",
   "es": "Debe especificar al menos uno de costStatementOptIn o roleId.",
   "ja": "costStatementOptIn または roleId のうち 1 つ以上を指定する必要があります。",
   "zh": "必须至少指定 costStatementOptIn 或 roleId 之一。"
  },
  "costStatementOptIn 필드는 불리언이어야 합니다.": {
   "en": "The costStatementOptIn field must be a boolean.",
   "es": "El campo costStatementOptIn debe ser un booleano.",
   "ja": "costStatementOptIn フィールドはブール値である必要があります。",
   "zh": "costStatementOptIn 字段必须是布尔值。"
  },
  "custom 인증 URL 이 설정되지 않았습니다.": {
   "en": "The custom authentication URL is not set.",
   "es": "La URL de autenticación custom no está configurada.",
   "ja": "custom 認証 URL が設定されていません。",
   "zh": "未设置 custom 认证 URL。"
  },
  "custom 인증은 webCustomAuthUrl 이 필요합니다.": {
   "en": "custom authentication requires webCustomAuthUrl.",
   "es": "La autenticación custom requiere webCustomAuthUrl.",
   "ja": "custom 認証には webCustomAuthUrl が必要です。",
   "zh": "custom 认证需要 webCustomAuthUrl。"
  },
  "data URL 은 base64 인코딩이어야 합니다.": {
   "en": "A data URL must be base64-encoded.",
   "es": "Una data URL debe estar codificada en base64.",
   "ja": "data URL は base64 エンコードである必要があります。",
   "zh": "data URL 必须是 base64 编码。"
  },
  "data 가 올바른 base64 가 아닙니다.": {
   "en": "data is not valid base64.",
   "es": "data no es un base64 válido.",
   "ja": "data が正しい base64 ではありません。",
   "zh": "data 不是有效的 base64。"
  },
  "data 는 base64 문자열이어야 합니다.": {
   "en": "data must be a base64 string.",
   "es": "data debe ser una cadena base64.",
   "ja": "data は base64 文字列である必要があります。",
   "zh": "data 必须是 base64 字符串。"
  },
  "data 의 키는 비어 있지 않은 문자열이어야 합니다.": {
   "en": "Keys in data must be non-empty strings.",
   "es": "Las claves de data deben ser cadenas de texto no vacías.",
   "ja": "data のキーは空でない文字列である必要があります。",
   "zh": "data 的键必须是非空字符串。"
  },
  "data 필드는 객체여야 합니다.": {
   "en": "The data field must be an object.",
   "es": "El campo data debe ser un objeto.",
   "ja": "data フィールドはオブジェクトである必要があります。",
   "zh": "data 字段必须是对象。"
  },
  "data 필드는 필수입니다.": {
   "en": "The data field is required.",
   "es": "El campo data es obligatorio.",
   "ja": "data フィールドは必須です。",
   "zh": "data 字段为必填项。"
  },
  "dataset-service 응답 형식이 올바르지 않습니다.": {
   "en": "The dataset-service response format is invalid.",
   "es": "El formato de respuesta de dataset-service no es válido.",
   "ja": "dataset-service の応答形式が正しくありません。",
   "zh": "dataset-service 的响应格式无效。"
  },
  "datasetId 가 필요합니다 — 설명할 입력(시험 집합)을 가진 데이터셋입니다.": {
   "en": "datasetId is required — a dataset that has the inputs (test set) to explain.",
   "es": "Se requiere datasetId: un dataset que contenga las entradas (conjunto de prueba) que se van a explicar.",
   "ja": "datasetId が必要です — 説明対象の入力 (テストセット) を持つデータセットです。",
   "zh": "需要 datasetId — 即包含待解释输入 (测试集) 的数据集。"
  },
  "datasetId 가 필요합니다.": {
   "en": "datasetId is required.",
   "es": "Se requiere datasetId.",
   "ja": "datasetId が必要です。",
   "zh": "需要 datasetId。"
  },
  "datasetId 에 해당하는 데이터셋이 없습니다.": {
   "en": "No dataset matches datasetId.",
   "es": "No existe ningún dataset que corresponda a datasetId.",
   "ja": "datasetId に該当するデータセットがありません。",
   "zh": "没有与 datasetId 对应的数据集。"
  },
  "datasetType 이 'objectStorage' 이면 objBucket 또는 sourcePath 가 필요합니다.": {
   "en": "If datasetType is 'objectStorage', objBucket or sourcePath is required.",
   "es": "Si datasetType es 'objectStorage', se requiere objBucket o sourcePath.",
   "ja": "datasetType が 'objectStorage' の場合、objBucket または sourcePath が必要です。",
   "zh": "当 datasetType 为 'objectStorage' 时,需要 objBucket 或 sourcePath。"
  },
  "decide 는 워크스페이스 도구 팩 · 팩 에이전트 도구 카탈로그에만 씁니다 — 다른 도구는 call 로.": {
   "en": "decide is only used for workspace tool packs and pack agent tool catalogs — use call for other tools.",
   "es": "decide solo se usa para los paquetes de herramientas del espacio de trabajo y los catálogos de herramientas de agentes de paquete; para otras herramientas, use call.",
   "ja": "decide はワークスペースのツールパック・パックエージェントのツールカタログにのみ使用します — 他のツールは call を使ってください。",
   "zh": "decide 仅用于工作区工具包和工具包智能体的工具目录 — 其他工具请使用 call。"
  },
  "decision 은 allowed · denied 중 하나입니다.": {
   "en": "decision must be one of allowed · denied.",
   "es": "decision debe ser uno de allowed · denied.",
   "ja": "decision は allowed · denied のいずれかです。",
   "zh": "decision 必须是 allowed · denied 之一。"
  },
  "defaultRoleIds 는 문자열 배열이어야 합니다.": {
   "en": "defaultRoleIds must be an array of strings.",
   "es": "defaultRoleIds debe ser una matriz de cadenas de texto.",
   "ja": "defaultRoleIds は文字列の配列である必要があります。",
   "zh": "defaultRoleIds 必须是字符串数组。"
  },
  "delegateId 쿼리 파라미터는 필수입니다.": {
   "en": "The delegateId query parameter is required.",
   "es": "El parámetro de consulta delegateId es obligatorio.",
   "ja": "delegateId クエリパラメーターは必須です。",
   "zh": "delegateId 查询参数为必填项。"
  },
  "delegateUserId 필드는 문자열이거나 null 이어야 합니다.": {
   "en": "The delegateUserId field must be a string or null.",
   "es": "El campo delegateUserId debe ser una cadena de texto o null.",
   "ja": "delegateUserId フィールドは文字列または null である必要があります。",
   "zh": "delegateUserId 字段必须是字符串或 null。"
  },
  "description 필드는 null 일 수 없습니다.": {
   "en": "The description field cannot be null.",
   "es": "El campo description no puede ser null.",
   "ja": "description フィールドは null にできません。",
   "zh": "description 字段不能为 null。"
  },
  "description 필드는 문자열이어야 합니다.": {
   "en": "The description field must be a string.",
   "es": "El campo description debe ser una cadena de texto.",
   "ja": "description フィールドは文字列である必要があります。",
   "zh": "description 字段必须是字符串。"
  },
  "description 필드는 필수입니다.": {
   "en": "The description field is required.",
   "es": "El campo description es obligatorio.",
   "ja": "description フィールドは必須です。",
   "zh": "description 字段为必填项。"
  },
  "devEnvironmentSettings 의 키는 64자를 넘을 수 없습니다.": {
   "en": "Keys in devEnvironmentSettings cannot exceed 64 characters.",
   "es": "Las claves de devEnvironmentSettings no pueden superar los 64 caracteres.",
   "ja": "devEnvironmentSettings のキーは 64 文字を超えられません。",
   "zh": "devEnvironmentSettings 的键不能超过 64 个字符。"
  },
  "devEnvironmentSettings 의 키는 개발 환경 id 문자열이어야 합니다.": {
   "en": "Keys in devEnvironmentSettings must be development environment id strings.",
   "es": "Las claves de devEnvironmentSettings deben ser cadenas con el id del entorno de desarrollo.",
   "ja": "devEnvironmentSettings のキーは開発環境 id の文字列である必要があります。",
   "zh": "devEnvironmentSettings 的键必须是开发环境 id 字符串。"
  },
  "developmentEnvironment 는 16자 이하 문자열이어야 합니다.": {
   "en": "developmentEnvironment must be a string of 16 characters or fewer.",
   "es": "developmentEnvironment debe ser una cadena de 16 caracteres o menos.",
   "ja": "developmentEnvironment は 16 文字以下の文字列である必要があります。",
   "zh": "developmentEnvironment 必须是不超过 16 个字符的字符串。"
  },
  "developmentProjectId 가 너무 깁니다.": {
   "en": "developmentProjectId is too long.",
   "es": "developmentProjectId es demasiado largo.",
   "ja": "developmentProjectId が長すぎます。",
   "zh": "developmentProjectId 过长。"
  },
  "developmentProjectId 는 64자 이하 문자열이어야 합니다.": {
   "en": "developmentProjectId must be a string of 64 characters or fewer.",
   "es": "developmentProjectId debe ser una cadena de 64 caracteres o menos.",
   "ja": "developmentProjectId は 64 文字以下の文字列である必要があります。",
   "zh": "developmentProjectId 必须是不超过 64 个字符的字符串。"
  },
  "developmentProjectId 는 비어 있지 않은 문자열이어야 합니다.": {
   "en": "developmentProjectId must be a non-empty string.",
   "es": "developmentProjectId debe ser una cadena de texto no vacía.",
   "ja": "developmentProjectId は空でない文字列である必要があります。",
   "zh": "developmentProjectId 必须是非空字符串。"
  },
  "documents 는 비어 있지 않은 문자열 배열이어야 합니다.": {
   "en": "documents must be a non-empty array of strings.",
   "es": "documents debe ser una matriz no vacía de cadenas de texto.",
   "ja": "documents は空でない文字列の配列である必要があります。",
   "zh": "documents 必须是非空字符串数组。"
  },
  "edges 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in edges must be an object.",
   "es": "Cada elemento de edges debe ser un objeto.",
   "ja": "edges の各項目はオブジェクトである必要があります。",
   "zh": "edges 的每一项都必须是对象。"
  },
  "email 형식이 올바르지 않습니다.": {
   "en": "The email format is invalid.",
   "es": "El formato de email no es válido.",
   "ja": "email の形式が正しくありません。",
   "zh": "email 格式无效。"
  },
  "embedColor 는 #rrggbb 형식의 색이어야 합니다.": {
   "en": "embedColor must be a color in #rrggbb format.",
   "es": "embedColor debe ser un color en formato #rrggbb.",
   "ja": "embedColor は #rrggbb 形式の色である必要があります。",
   "zh": "embedColor 必须是 #rrggbb 格式的颜色。"
  },
  "embedPosition 은 right/left 중 하나여야 합니다.": {
   "en": "embedPosition must be either right or left.",
   "es": "embedPosition debe ser right o left.",
   "ja": "embedPosition は right/left のいずれかである必要があります。",
   "zh": "embedPosition 必须是 right/left 之一。"
  },
  "embedTooltip 은 문자열이어야 합니다.": {
   "en": "embedTooltip must be a string.",
   "es": "embedTooltip debe ser una cadena de texto.",
   "ja": "embedTooltip は文字列である必要があります。",
   "zh": "embedTooltip 必须是字符串。"
  },
  "embeddingServingId 는 내부 런타임 서빙(임베딩)의 id 여야 합니다.": {
   "en": "embeddingServingId must be the id of an internal runtime serving (embedding).",
   "es": "embeddingServingId debe ser el id de un serving de runtime interno (embedding).",
   "ja": "embeddingServingId は内部ランタイムサービング (埋め込み) の id である必要があります。",
   "zh": "embeddingServingId 必须是内部运行时服务 (嵌入) 的 id。"
  },
  "embeddingServingId 는 문자열이어야 합니다.": {
   "en": "embeddingServingId must be a string.",
   "es": "embeddingServingId debe ser una cadena de texto.",
   "ja": "embeddingServingId は文字列である必要があります。",
   "zh": "embeddingServingId 必须是字符串。"
  },
  "enabled 는 boolean 입니다.": {
   "en": "enabled is a boolean.",
   "es": "enabled es un booleano.",
   "ja": "enabled は boolean です。",
   "zh": "enabled 是布尔值。"
  },
  "enabled(true/false)가 필요합니다.": {
   "en": "enabled (true/false) is required.",
   "es": "Se requiere enabled (true/false).",
   "ja": "enabled (true/false) が必要です。",
   "zh": "需要 enabled (true/false)。"
  },
  "enabledTools 가 필요합니다.": {
   "en": "enabledTools is required.",
   "es": "Se requiere enabledTools.",
   "ja": "enabledTools が必要です。",
   "zh": "需要 enabledTools。"
  },
  "enabledTools 는 도구 이름(문자열) 배열이어야 합니다.": {
   "en": "enabledTools must be an array of tool names (strings).",
   "es": "enabledTools debe ser una matriz de nombres de herramientas (cadenas de texto).",
   "ja": "enabledTools はツール名 (文字列) の配列である必要があります。",
   "zh": "enabledTools 必须是工具名称 (字符串) 数组。"
  },
  "entities 는 비어 있지 않은 객체 목록이어야 합니다.": {
   "en": "entities must be a non-empty list of objects.",
   "es": "entities debe ser una lista no vacía de objetos.",
   "ja": "entities は空でないオブジェクトのリストである必要があります。",
   "zh": "entities 必须是非空的对象列表。"
  },
  "entity 의 값은 문자열이나 숫자여야 합니다.": {
   "en": "Values in entity must be strings or numbers.",
   "es": "Los valores de entity deben ser cadenas de texto o números.",
   "ja": "entity の値は文字列または数値である必要があります。",
   "zh": "entity 的值必须是字符串或数字。"
  },
  "env 는 {name, value} 배열(최대 100개)이어야 합니다.": {
   "en": "env must be an array of {name, value} (up to 100).",
   "es": "env debe ser una matriz de {name, value} (hasta 100).",
   "ja": "env は {name, value} の配列 (最大 100 件) である必要があります。",
   "zh": "env 必须是 {name, value} 数组 (最多 100 项)。"
  },
  "env 의 name 이 올바르지 않습니다.": {
   "en": "The name in env is invalid.",
   "es": "El name de env no es válido.",
   "ja": "env の name が正しくありません。",
   "zh": "env 中的 name 无效。"
  },
  "envVars 는 [{name, value}] 배열이어야 합니다.": {
   "en": "envVars must be an array of [{name, value}].",
   "es": "envVars debe ser una matriz de [{name, value}].",
   "ja": "envVars は [{name, value}] の配列である必要があります。",
   "zh": "envVars 必须是 [{name, value}] 数组。"
  },
  "envVars[].name 이 필요합니다.": {
   "en": "envVars[].name is required.",
   "es": "Se requiere envVars[].name.",
   "ja": "envVars[].name が必要です。",
   "zh": "需要 envVars[].name。"
  },
  "evalParams 필드는 객체여야 합니다.": {
   "en": "The evalParams field must be an object.",
   "es": "El campo evalParams debe ser un objeto.",
   "ja": "evalParams フィールドはオブジェクトである必要があります。",
   "zh": "evalParams 字段必须是对象。"
  },
  "eventId 가 이 시설물의 이벤트가 아닙니다.": {
   "en": "eventId is not an event of this facility.",
   "es": "eventId no es un evento de esta instalación.",
   "ja": "eventId はこの施設のイベントではありません。",
   "zh": "eventId 不是该设施的事件。"
  },
  "exec 의존성이 설치되지 않았습니다.": {
   "en": "The exec dependency is not installed.",
   "es": "La dependencia exec no está instalada.",
   "ja": "exec の依存関係がインストールされていません。",
   "zh": "未安装 exec 依赖项。"
  },
  "exp 가 올바르지 않습니다.": {
   "en": "exp is invalid.",
   "es": "exp no es válido.",
   "ja": "exp が正しくありません。",
   "zh": "exp 无效。"
  },
  "external 은 객체여야 합니다.": {
   "en": "external must be an object.",
   "es": "external debe ser un objeto.",
   "ja": "external はオブジェクトである必要があります。",
   "zh": "external 必须是对象。"
  },
  "external.keyMode 값은 system 또는 user 여야 합니다.": {
   "en": "The external.keyMode value must be system or user.",
   "es": "El valor de external.keyMode debe ser system o user.",
   "ja": "external.keyMode の値は system または user である必要があります。",
   "zh": "external.keyMode 的值必须是 system 或 user。"
  },
  "externalAccess 는 객체여야 합니다.": {
   "en": "externalAccess must be an object.",
   "es": "externalAccess debe ser un objeto.",
   "ja": "externalAccess はオブジェクトである必要があります。",
   "zh": "externalAccess 必须是对象。"
  },
  "externalAccess.domainId 는 64자 이하 문자열이어야 합니다.": {
   "en": "externalAccess.domainId must be a string of 64 characters or fewer.",
   "es": "externalAccess.domainId debe ser una cadena de 64 caracteres o menos.",
   "ja": "externalAccess.domainId は 64 文字以下の文字列である必要があります。",
   "zh": "externalAccess.domainId 必须是不超过 64 个字符的字符串。"
  },
  "externalAccess.enabled 는 boolean 이어야 합니다.": {
   "en": "externalAccess.enabled must be a boolean.",
   "es": "externalAccess.enabled debe ser un booleano.",
   "ja": "externalAccess.enabled は boolean である必要があります。",
   "zh": "externalAccess.enabled 必须是布尔值。"
  },
  "externalAccess.routeType 은 subdomain 또는 subpath 여야 합니다.": {
   "en": "externalAccess.routeType must be subdomain or subpath.",
   "es": "externalAccess.routeType debe ser subdomain o subpath.",
   "ja": "externalAccess.routeType は subdomain または subpath である必要があります。",
   "zh": "externalAccess.routeType 必须是 subdomain 或 subpath。"
  },
  "externalAccess.subdomain 은 영문 소문자·숫자·하이픈 1~63자여야 합니다(앞뒤 하이픈 불가).": {
   "en": "externalAccess.subdomain must be 1 to 63 characters of lowercase letters, digits, and hyphens (no leading or trailing hyphen).",
   "es": "externalAccess.subdomain debe tener de 1 a 63 caracteres entre minúsculas, números y guiones (sin guion al inicio ni al final).",
   "ja": "externalAccess.subdomain は英小文字・数字・ハイフンの 1~63 文字である必要があります (先頭と末尾のハイフンは不可)。",
   "zh": "externalAccess.subdomain 必须是 1~63 个英文小写字母、数字或连字符 (首尾不能是连字符)。"
  },
  "externalRunId 는 1 ~ 128자입니다.": {
   "en": "externalRunId must be 1 to 128 characters.",
   "es": "externalRunId debe tener de 1 a 128 caracteres.",
   "ja": "externalRunId は 1~128 文字です。",
   "zh": "externalRunId 为 1~128 个字符。"
  },
  "featureService 또는 features(['뷰:피처', …]) 가 필요합니다.": {
   "en": "featureService or features (['view:feature', …]) is required.",
   "es": "Se requiere featureService o features (['vista:característica', …]).",
   "ja": "featureService または features (['ビュー:フィーチャー', …]) が必要です。",
   "zh": "需要 featureService 或 features (['视图:特征', …])。"
  },
  "featureServiceId 가 필요합니다.": {
   "en": "featureServiceId is required.",
   "es": "Se requiere featureServiceId.",
   "ja": "featureServiceId が必要です。",
   "zh": "需要 featureServiceId。"
  },
  "features 는 하나 이상의 {featureViewId, features[]} 목록이어야 합니다.": {
   "en": "features must be a list of one or more {featureViewId, features[]}.",
   "es": "features debe ser una lista de uno o más {featureViewId, features[]}.",
   "ja": "features は 1 つ以上の {featureViewId, features[]} のリストである必要があります。",
   "zh": "features 必须是包含一个或多个 {featureViewId, features[]} 的列表。"
  },
  "features 항목은 객체여야 합니다.": {
   "en": "A features item must be an object.",
   "es": "Un elemento de features debe ser un objeto.",
   "ja": "features の項目はオブジェクトである必要があります。",
   "zh": "features 的每一项必须是对象。"
  },
  "features[].features 는 문자열 목록이어야 합니다.": {
   "en": "features[].features must be a list of strings.",
   "es": "features[].features debe ser una lista de cadenas de texto.",
   "ja": "features[].features は文字列のリストである必要があります。",
   "zh": "features[].features 必须是字符串列表。"
  },
  "file 타입 파라미터는 문자열 값이 아니라 파일로 올려야 합니다(multipart file:<key>): ": {
   "en": "A file-type parameter must be uploaded as a file, not a string value (multipart file:<key>): ",
   "es": "Un parámetro de tipo file debe subirse como archivo, no como cadena de texto (multipart file:<key>): ",
   "ja": "file タイプのパラメーターは文字列値ではなくファイルとしてアップロードする必要があります (multipart file:<key>): ",
   "zh": "file 类型的参数必须以文件形式上传,而不是字符串值 (multipart file:<key>): "
  },
  "file 타입이 아닌 파라미터에 파일이 올라왔습니다: ": {
   "en": "A file was uploaded for a parameter that is not of type file: ",
   "es": "Se subió un archivo para un parámetro que no es de tipo file: ",
   "ja": "file タイプではないパラメーターにファイルがアップロードされました: ",
   "zh": "为非 file 类型的参数上传了文件: "
  },
  "file 필드(multipart)가 필요합니다.": {
   "en": "The file field (multipart) is required.",
   "es": "Se requiere el campo file (multipart).",
   "ja": "file フィールド (multipart) が必要です。",
   "zh": "需要 file 字段 (multipart)。"
  },
  "file 필드에 PDF 파일이 필요합니다.": {
   "en": "A PDF file is required in the file field.",
   "es": "Se requiere un archivo PDF en el campo file.",
   "ja": "file フィールドに PDF ファイルが必要です。",
   "zh": "file 字段中需要 PDF 文件。"
  },
  "fileId 와 knowledgeBaseId 가 필요합니다.": {
   "en": "fileId and knowledgeBaseId are required.",
   "es": "Se requieren fileId y knowledgeBaseId.",
   "ja": "fileId と knowledgeBaseId が必要です。",
   "zh": "需要 fileId 和 knowledgeBaseId。"
  },
  "fileIds 는 문자열 배열이어야 합니다.": {
   "en": "fileIds must be an array of strings.",
   "es": "fileIds debe ser una matriz de cadenas de texto.",
   "ja": "fileIds は文字列の配列である必要があります。",
   "zh": "fileIds 必须是字符串数组。"
  },
  "fileSettings 는 객체여야 합니다.": {
   "en": "fileSettings must be an object.",
   "es": "fileSettings debe ser un objeto.",
   "ja": "fileSettings はオブジェクトである必要があります。",
   "zh": "fileSettings 必须是对象。"
  },
  "files 는 파일 이름 목록(비우면 전부)": {
   "en": "files is a list of file names (empty means all)",
   "es": "files es una lista de nombres de archivo (vacía = todos)",
   "ja": "files はファイル名の一覧(空なら全部)",
   "zh": "files 为文件名列表(留空则为全部)"
  },
  "finishedAt 은 requestedAt 보다 이를 수 없습니다.": {
   "en": "finishedAt cannot be earlier than requestedAt.",
   "es": "finishedAt no puede ser anterior a requestedAt.",
   "ja": "finishedAt は requestedAt より前にできません。",
   "zh": "finishedAt 不能早于 requestedAt。"
  },
  "finops-service 0.4.0 부터 검사하지 않는다 — 단가·월 마감·정산·수집·사용자 예산은 관리자 역할만, 프로젝트 예산은 관리자와 그 프로젝트의 프로젝트 관리자만 바꾼다. 이 권한을 가진 Role 도 관리 권한을 얻지 않는다.": {
   "en": "Not checked since finops-service 0.4.0 — unit prices, monthly closing, settlement, collection, and user budgets can only be changed by the administrator role, and project budgets only by administrators and that project's project administrators. A Role that holds this permission does not gain administrative rights either.",
   "es": "Desde finops-service 0.4.0 no se comprueba: los precios unitarios, el cierre mensual, la liquidación, la recopilación y los presupuestos de usuario solo los puede cambiar el rol de administrador, y los presupuestos de proyecto solo los administradores y los administradores de ese proyecto. Un Role que tenga este permiso tampoco obtiene permisos de administración.",
   "ja": "finops-service 0.4.0 以降は検査しません — 単価・月次締め・精算・収集・ユーザー予算は管理者ロールのみ、プロジェクト予算は管理者とそのプロジェクトのプロジェクト管理者のみが変更できます。この権限を持つ Role も管理権限は得られません。",
   "zh": "自 finops-service 0.4.0 起不再检查 — 单价、月度结账、结算、收集和用户预算仅管理员角色可以修改,项目预算仅管理员和该项目的项目管理员可以修改。拥有此权限的 Role 也不会获得管理权限。"
  },
  "flow 는 배열이어야 합니다.": {
   "en": "flow must be an array.",
   "es": "flow debe ser una matriz.",
   "ja": "flow は配列である必要があります。",
   "zh": "flow 必须是数组。"
  },
  "flow 의 branches 각 항목은 task 셀 배열이어야 합니다.": {
   "en": "Each item in the branches of flow must be an array of task cells.",
   "es": "Cada elemento de branches en flow debe ser una matriz de celdas task.",
   "ja": "flow の branches の各項目は task セルの配列である必要があります。",
   "zh": "flow 的 branches 中每一项必须是 task 单元格数组。"
  },
  "flow 의 branches 는 배열이어야 합니다.": {
   "en": "The branches of flow must be an array.",
   "es": "branches de flow debe ser una matriz.",
   "ja": "flow の branches は配列である必要があります。",
   "zh": "flow 的 branches 必须是数组。"
  },
  "flow 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in flow must be an object.",
   "es": "Cada elemento de flow debe ser un objeto.",
   "ja": "flow の各項目はオブジェクトである必要があります。",
   "zh": "flow 的每一项都必须是对象。"
  },
  "folderId 는 문자열 또는 null 이어야 합니다.": {
   "en": "folderId must be a string or null.",
   "es": "folderId debe ser una cadena de texto o null.",
   "ja": "folderId は文字列または null である必要があります。",
   "zh": "folderId 必须是字符串或 null。"
  },
  "form 은 객체여야 합니다.": {
   "en": "form must be an object.",
   "es": "form debe ser un objeto.",
   "ja": "form はオブジェクトである必要があります。",
   "zh": "form 必须是对象。"
  },
  "formValues 의 키는 비어 있지 않은 문자열이어야 합니다.": {
   "en": "Keys in formValues must be non-empty strings.",
   "es": "Las claves de formValues deben ser cadenas de texto no vacías.",
   "ja": "formValues のキーは空でない文字列である必要があります。",
   "zh": "formValues 的键必须是非空字符串。"
  },
  "formValues 필드는 객체여야 합니다.": {
   "en": "The formValues field must be an object.",
   "es": "El campo formValues debe ser un objeto.",
   "ja": "formValues フィールドはオブジェクトである必要があります。",
   "zh": "formValues 字段必须是对象。"
  },
  "from 은 to 보다 앞이어야 합니다.": {
   "en": "from must be earlier than to.",
   "es": "from debe ser anterior a to.",
   "ja": "from は to より前である必要があります。",
   "zh": "from 必须早于 to。"
  },
  "from 은 to 보다 클 수 없습니다.": {
   "en": "from cannot be greater than to.",
   "es": "from no puede ser mayor que to.",
   "ja": "from は to より大きくできません。",
   "zh": "from 不能大于 to。"
  },
  "from 이 to 보다 늦습니다.": {
   "en": "from is later than to.",
   "es": "from es posterior a to.",
   "ja": "from が to より後になっています。",
   "zh": "from 晚于 to。"
  },
  "from 이 필요하고 to 보다 앞이어야 합니다.": {
   "en": "from is required and must be earlier than to.",
   "es": "Se requiere from y debe ser anterior a to.",
   "ja": "from が必要で、to より前である必要があります。",
   "zh": "需要 from,且必须早于 to。"
  },
  "github 유형은 외부 저장소를 가리켜 스냅샷을 만들지 않습니다(objectStorage/git 만).": {
   "en": "The github type points to an external repository and does not create a snapshot (only objectStorage/git do).",
   "es": "El tipo github apunta a un repositorio externo y no crea una instantánea (solo objectStorage/git lo hacen).",
   "ja": "github タイプは外部リポジトリを指すため、スナップショットを作成しません (objectStorage/git のみ)。",
   "zh": "github 类型指向外部仓库,不会创建快照 (仅 objectStorage/git 会创建)。"
  },
  "grade 는 A~E 여야 합니다.": {
   "en": "grade must be A to E.",
   "es": "grade debe ser de A a E.",
   "ja": "grade は A~E である必要があります。",
   "zh": "grade 必须是 A~E。"
  },
  "grant_type 은 authorization_code 만 지원합니다.": {
   "en": "grant_type supports only authorization_code.",
   "es": "grant_type solo admite authorization_code.",
   "ja": "grant_type は authorization_code のみサポートします。",
   "zh": "grant_type 仅支持 authorization_code。"
  },
  "grants 는 객체여야 합니다.": {
   "en": "grants must be an object.",
   "es": "grants debe ser un objeto.",
   "ja": "grants はオブジェクトである必要があります。",
   "zh": "grants 必须是对象。"
  },
  "groups 는 1~10개 목록이어야 합니다.": {
   "en": "groups must be a list of 1 to 10 items.",
   "es": "groups debe ser una lista de 1 a 10 elementos.",
   "ja": "groups は 1~10 件のリストである必要があります。",
   "zh": "groups 必须是包含 1~10 项的列表。"
  },
  "groups 는 객체여야 합니다.": {
   "en": "groups must be an object.",
   "es": "groups debe ser un objeto.",
   "ja": "groups はオブジェクトである必要があります。",
   "zh": "groups 必须是对象。"
  },
  "groups 의 weight 합이 0 입니다.": {
   "en": "The sum of weight in groups is 0.",
   "es": "La suma de weight en groups es 0.",
   "ja": "groups の weight の合計が 0 です。",
   "zh": "groups 中 weight 的总和为 0。"
  },
  "groups 항목은 객체여야 합니다.": {
   "en": "A groups item must be an object.",
   "es": "Un elemento de groups debe ser un objeto.",
   "ja": "groups の項目はオブジェクトである必要があります。",
   "zh": "groups 的每一项必须是对象。"
  },
  "guardrails 는 객체여야 합니다.": {
   "en": "guardrails must be an object.",
   "es": "guardrails debe ser un objeto.",
   "ja": "guardrails はオブジェクトである必要があります。",
   "zh": "guardrails 必须是对象。"
  },
  "harborUrl 에는 공백을 넣을 수 없습니다.": {
   "en": "harborUrl cannot contain whitespace.",
   "es": "harborUrl no puede contener espacios en blanco.",
   "ja": "harborUrl に空白を含めることはできません。",
   "zh": "harborUrl 中不能包含空格。"
  },
  "iconEmoji 는 비어 있지 않은 문자열이어야 합니다.": {
   "en": "iconEmoji must be a non-empty string.",
   "es": "iconEmoji debe ser una cadena de texto no vacía.",
   "ja": "iconEmoji は空でない文字列である必要があります。",
   "zh": "iconEmoji 必须是非空字符串。"
  },
  "iconEmoji 에 쓸 수 없는 문자가 있습니다.": {
   "en": "iconEmoji contains characters that cannot be used.",
   "es": "iconEmoji contiene caracteres que no se pueden usar.",
   "ja": "iconEmoji に使用できない文字が含まれています。",
   "zh": "iconEmoji 中包含不可使用的字符。"
  },
  "iconType 은 emoji/image/null 중 하나여야 합니다.": {
   "en": "iconType must be one of emoji/image/null.",
   "es": "iconType debe ser emoji/image/null.",
   "ja": "iconType は emoji/image/null のいずれかである必要があります。",
   "zh": "iconType 必须是 emoji/image/null 之一。"
  },
  "iconType=emoji 는 iconEmoji 가 필요합니다.": {
   "en": "iconType=emoji requires iconEmoji.",
   "es": "iconType=emoji requiere iconEmoji.",
   "ja": "iconType=emoji には iconEmoji が必要です。",
   "zh": "iconType=emoji 需要 iconEmoji。"
  },
  "iconType=image 는 먼저 PUT /agents/{id}/icon 으로 이미지를 올려야 합니다.": {
   "en": "For iconType=image, you must first upload the image with PUT /agents/{id}/icon.",
   "es": "Para iconType=image, primero debe subir la imagen con PUT /agents/{id}/icon.",
   "ja": "iconType=image の場合は、先に PUT /agents/{id}/icon で画像をアップロードする必要があります。",
   "zh": "iconType=image 时,必须先通过 PUT /agents/{id}/icon 上传图片。"
  },
  "id 와 password 가 필요합니다.": {
   "en": "id and password are required.",
   "es": "Se requieren id y password.",
   "ja": "id と password が必要です。",
   "zh": "需要 id 和 password。"
  },
  "idleShutdown 필드는 객체여야 합니다.": {
   "en": "The idleShutdown field must be an object.",
   "es": "El campo idleShutdown debe ser un objeto.",
   "ja": "idleShutdown フィールドはオブジェクトである必要があります。",
   "zh": "idleShutdown 字段必须是对象。"
  },
  "idleShutdown.idleMinutes 는 7일(10080분)을 넘을 수 없습니다.": {
   "en": "idleShutdown.idleMinutes cannot exceed 7 days (10080 minutes).",
   "es": "idleShutdown.idleMinutes no puede superar 7 días (10080 minutos).",
   "ja": "idleShutdown.idleMinutes は 7 日 (10080 分) を超えられません。",
   "zh": "idleShutdown.idleMinutes 不能超过 7 天 (10080 分钟)。"
  },
  "image 는 500자 이하 문자열이어야 합니다.": {
   "en": "image must be a string of 500 characters or fewer.",
   "es": "image debe ser una cadena de 500 caracteres o menos.",
   "ja": "image は 500 文字以下の文字列である必要があります。",
   "zh": "image 必须是不超过 500 个字符的字符串。"
  },
  "image 에 팩 이미지(레지스트리/이름:태그)를 주세요.": {
   "en": "Provide a pack image (registry/name:tag) in image.",
   "es": "Indique en image una imagen de paquete (registro/nombre:etiqueta).",
   "ja": "image にパックイメージ (レジストリ/名前:タグ) を指定してください。",
   "zh": "请在 image 中提供工具包镜像 (registry/name:tag)。"
  },
  "imageId 필드는 필수입니다.": {
   "en": "The imageId field is required.",
   "es": "El campo imageId es obligatorio.",
   "ja": "imageId フィールドは必須です。",
   "zh": "imageId 字段为必填项。"
  },
  "imageTypes 필드는 최소 1개의 이미지 유형을 담아야 합니다.": {
   "en": "The imageTypes field must contain at least one image type.",
   "es": "El campo imageTypes debe contener al menos un tipo de imagen.",
   "ja": "imageTypes フィールドには 1 つ以上のイメージタイプを含める必要があります。",
   "zh": "imageTypes 字段必须至少包含一个镜像类型。"
  },
  "input 은 객체여야 합니다.": {
   "en": "input must be an object.",
   "es": "input debe ser un objeto.",
   "ja": "input はオブジェクトである必要があります。",
   "zh": "input 必须是对象。"
  },
  "input.options 는 객체여야 합니다.": {
   "en": "input.options must be an object.",
   "es": "input.options debe ser un objeto.",
   "ja": "input.options はオブジェクトである必要があります。",
   "zh": "input.options 必须是对象。"
  },
  "input.projectKey 가 필요합니다(영문 · 숫자 · . _ -).": {
   "en": "input.projectKey is required (letters, digits, . _ -).",
   "es": "Se requiere input.projectKey (letras, números, . _ -).",
   "ja": "input.projectKey が必要です (英字・数字・. _ -)。",
   "zh": "需要 input.projectKey (英文字母、数字、. _ -)。"
  },
  "instances 는 최소 1개가 필요합니다.": {
   "en": "At least 1 instance is required in instances.",
   "es": "Se requiere al menos 1 elemento en instances.",
   "ja": "instances には最低 1 つ必要です。",
   "zh": "instances 至少需要 1 个。"
  },
  "instances 필드는 배열이어야 합니다.": {
   "en": "The instances field must be an array.",
   "es": "El campo instances debe ser una matriz.",
   "ja": "instances フィールドは配列である必要があります。",
   "zh": "instances 字段必须是数组。"
  },
  "instances 필드는 필수입니다.": {
   "en": "The instances field is required.",
   "es": "El campo instances es obligatorio.",
   "ja": "instances フィールドは必須です。",
   "zh": "instances 字段为必填项。"
  },
  "instruction 은 500자 이하 문자열이어야 합니다.": {
   "en": "instruction must be a string of 500 characters or fewer.",
   "es": "instruction debe ser una cadena de 500 caracteres o menos.",
   "ja": "instruction は 500 文字以下の文字列である必要があります。",
   "zh": "instruction 必须是不超过 500 个字符的字符串。"
  },
  "issuer 는 http(s) 주소여야 합니다.": {
   "en": "issuer must be an http(s) address.",
   "es": "issuer debe ser una dirección http(s).",
   "ja": "issuer は http(s) アドレスである必要があります。",
   "zh": "issuer 必须是 http(s) 地址。"
  },
  "items 가 필요합니다.": {
   "en": "items is required.",
   "es": "Se requiere items.",
   "ja": "items が必要です。",
   "zh": "需要 items。"
  },
  "items 는 목록이어야 합니다.": {
   "en": "items must be a list.",
   "es": "items debe ser una lista.",
   "ja": "items はリストである必要があります。",
   "zh": "items 必须是列表。"
  },
  "items 는 비어 있지 않은 배열이어야 합니다.": {
   "en": "items must be a non-empty array.",
   "es": "items debe ser una matriz no vacía.",
   "ja": "items は空でない配列である必要があります。",
   "zh": "items 必须是非空数组。"
  },
  "items 배열이 필요합니다.": {
   "en": "An items array is required.",
   "es": "Se requiere una matriz items.",
   "ja": "items 配列が必要です。",
   "zh": "需要 items 数组。"
  },
  "items 의 항목은 객체여야 합니다.": {
   "en": "Each entry in items must be an object.",
   "es": "Cada entrada de items debe ser un objeto.",
   "ja": "items の項目はオブジェクトである必要があります。",
   "zh": "items 中的每一项必须是对象。"
  },
  "items(배열) 또는 jsonl(문자열)이 필요합니다.": {
   "en": "items (array) or jsonl (string) is required.",
   "es": "Se requiere items (matriz) o jsonl (cadena de texto).",
   "ja": "items (配列) または jsonl (文字列) が必要です。",
   "zh": "需要 items (数组) 或 jsonl (字符串)。"
  },
  "items[] 는 {kind, channels} 여야 합니다.": {
   "en": "items[] must be {kind, channels}.",
   "es": "items[] debe ser {kind, channels}.",
   "ja": "items[] は {kind, channels} である必要があります。",
   "zh": "items[] 必须是 {kind, channels}。"
  },
  "jsonl 은 문자열이어야 합니다.": {
   "en": "jsonl must be a string.",
   "es": "jsonl debe ser una cadena de texto.",
   "ja": "jsonl は文字列である必要があります。",
   "zh": "jsonl 必须是字符串。"
  },
  "k8s API 에 연결할 수 없습니다.": {
   "en": "Cannot connect to the k8s API.",
   "es": "No se puede conectar con la API de k8s.",
   "ja": "k8s API に接続できません。",
   "zh": "无法连接到 k8s API。"
  },
  "k8s-cluster-service 에서 클러스터 목록을 가져오지 못했습니다.": {
   "en": "Could not get the cluster list from k8s-cluster-service.",
   "es": "No se pudo obtener la lista de clústeres de k8s-cluster-service.",
   "ja": "k8s-cluster-service からクラスター一覧を取得できませんでした。",
   "zh": "无法从 k8s-cluster-service 获取集群列表。"
  },
  "kafka-python 이 설치되어 있지 않습니다.": {
   "en": "kafka-python is not installed.",
   "es": "kafka-python no está instalado.",
   "ja": "kafka-python がインストールされていません。",
   "zh": "未安装 kafka-python。"
  },
  "key 쿼리 파라미터가 필요합니다.": {
   "en": "The key query parameter is required.",
   "es": "Se requiere el parámetro de consulta key.",
   "ja": "key クエリパラメーターが必要です。",
   "zh": "需要 key 查询参数。"
  },
  "key 필드는 문자열이어야 합니다.": {
   "en": "The key field must be a string.",
   "es": "El campo key debe ser una cadena de texto.",
   "ja": "key フィールドは文字列である必要があります。",
   "zh": "key 字段必须是字符串。"
  },
  "key 필드는 비어 있을 수 없습니다.": {
   "en": "The key field cannot be empty.",
   "es": "El campo key no puede estar vacío.",
   "ja": "key フィールドは空にできません。",
   "zh": "key 字段不能为空。"
  },
  "keys 는 에이전트 key 배열이어야 합니다.": {
   "en": "keys must be an array of agent keys.",
   "es": "keys debe ser una matriz de keys de agente.",
   "ja": "keys はエージェント key の配列である必要があります。",
   "zh": "keys 必须是智能体 key 数组。"
  },
  "kind 는 'passage' 또는 'query' 여야 합니다.": {
   "en": "kind must be 'passage' or 'query'.",
   "es": "kind debe ser 'passage' o 'query'.",
   "ja": "kind は 'passage' または 'query' である必要があります。",
   "zh": "kind 必须是 'passage' 或 'query'。"
  },
  "kind 는 native 또는 pack 입니다.": {
   "en": "kind is native or pack.",
   "es": "kind es native o pack.",
   "ja": "kind は native または pack です。",
   "zh": "kind 为 native 或 pack。"
  },
  "kind 는 openapi · mcp · workspace 중 하나여야 합니다.": {
   "en": "kind must be one of openapi · mcp · workspace.",
   "es": "kind debe ser uno de openapi · mcp · workspace.",
   "ja": "kind は openapi · mcp · workspace のいずれかである必要があります。",
   "zh": "kind 必须是 openapi · mcp · workspace 之一。"
  },
  "kind 는 query 또는 passage 여야 합니다.": {
   "en": "kind must be query or passage.",
   "es": "kind debe ser query o passage.",
   "ja": "kind は query または passage である必要があります。",
   "zh": "kind 必须是 query 或 passage。"
  },
  "kind 는 safety · bias · rag 중 하나입니다.": {
   "en": "kind is one of safety · bias · rag.",
   "es": "kind es uno de safety · bias · rag.",
   "ja": "kind は safety · bias · rag のいずれかです。",
   "zh": "kind 为 safety · bias · rag 之一。"
  },
  "kind 는 user · admin · all 중 하나입니다.": {
   "en": "kind is one of user · admin · all.",
   "es": "kind es uno de user · admin · all.",
   "ja": "kind は user · admin · all のいずれかです。",
   "zh": "kind 为 user · admin · all 之一。"
  },
  "kind 는 영소문자로 시작하는 1~40자(영소문자·숫자·_)여야 합니다.": {
   "en": "kind must be 1 to 40 characters starting with a lowercase letter (lowercase letters, digits, _).",
   "es": "kind debe tener de 1 a 40 caracteres y empezar por una letra minúscula (minúsculas, números, _).",
   "ja": "kind は英小文字で始まる 1~40 文字 (英小文字・数字・_) である必要があります。",
   "zh": "kind 必须是以英文小写字母开头的 1~40 个字符 (英文小写字母、数字、_)。"
  },
  "kind 는 영소문자로 시작하는 1~40자(영소문자·숫자·_)입니다.": {
   "en": "kind is 1 to 40 characters starting with a lowercase letter (lowercase letters, digits, _).",
   "es": "kind tiene de 1 a 40 caracteres y empieza por una letra minúscula (minúsculas, números, _).",
   "ja": "kind は英小文字で始まる 1~40 文字 (英小文字・数字・_) です。",
   "zh": "kind 为以英文小写字母开头的 1~40 个字符 (英文小写字母、数字、_)。"
  },
  "kind 와 channels 가 필요합니다.": {
   "en": "kind and channels are required.",
   "es": "Se requieren kind y channels.",
   "ja": "kind と channels が必要です。",
   "zh": "需要 kind 和 channels。"
  },
  "kubeconfig 를 해석할 수 없습니다(YAML 오류).": {
   "en": "Cannot parse the kubeconfig (YAML error).",
   "es": "No se puede interpretar el kubeconfig (error de YAML).",
   "ja": "kubeconfig を解釈できません (YAML エラー)。",
   "zh": "无法解析 kubeconfig (YAML 错误)。"
  },
  "kubeconfig 를 해석할 수 없습니다.": {
   "en": "Cannot parse the kubeconfig.",
   "es": "No se puede interpretar el kubeconfig.",
   "ja": "kubeconfig を解釈できません。",
   "zh": "无法解析 kubeconfig。"
  },
  "kubeconfig 에 API 서버 주소(server)가 없습니다.": {
   "en": "The kubeconfig has no API server address (server).",
   "es": "El kubeconfig no tiene dirección del servidor de API (server).",
   "ja": "kubeconfig に API サーバーアドレス (server) がありません。",
   "zh": "kubeconfig 中没有 API 服务器地址 (server)。"
  },
  "kubeconfig 에 API 서버 주소가 없습니다.": {
   "en": "The kubeconfig has no API server address.",
   "es": "El kubeconfig no tiene dirección del servidor de API.",
   "ja": "kubeconfig に API サーバーアドレスがありません。",
   "zh": "kubeconfig 中没有 API 服务器地址。"
  },
  "kubeconfig 에 인증 정보(토큰 또는 클라이언트 인증서)가 없습니다.": {
   "en": "The kubeconfig has no authentication information (token or client certificate).",
   "es": "El kubeconfig no tiene información de autenticación (token o certificado de cliente).",
   "ja": "kubeconfig に認証情報 (トークンまたはクライアント証明書) がありません。",
   "zh": "kubeconfig 中没有认证信息 (令牌或客户端证书)。"
  },
  "kubeconfig 의 인증서를 해석할 수 없습니다.": {
   "en": "Cannot parse the certificate in the kubeconfig.",
   "es": "No se puede interpretar el certificado del kubeconfig.",
   "ja": "kubeconfig の証明書を解釈できません。",
   "zh": "无法解析 kubeconfig 中的证书。"
  },
  "kubeconfig 형식이 올바르지 않습니다.": {
   "en": "The kubeconfig format is invalid.",
   "es": "El formato del kubeconfig no es válido.",
   "ja": "kubeconfig の形式が正しくありません。",
   "zh": "kubeconfig 格式无效。"
  },
  "label · folderId · priority 중 하나 이상이 필요합니다.": {
   "en": "At least one of label · folderId · priority is required.",
   "es": "Se requiere al menos uno de label · folderId · priority.",
   "ja": "label · folderId · priority のうち 1 つ以上が必要です。",
   "zh": "label · folderId · priority 中至少需要一个。"
  },
  "labelI18n 의 값은 문자열이어야 합니다.": {
   "en": "Values in labelI18n must be strings.",
   "es": "Los valores de labelI18n deben ser cadenas de texto.",
   "ja": "labelI18n の値は文字列である必要があります。",
   "zh": "labelI18n 的值必须是字符串。"
  },
  "labelI18n 필드는 객체여야 합니다.": {
   "en": "The labelI18n field must be an object.",
   "es": "El campo labelI18n debe ser un objeto.",
   "ja": "labelI18n フィールドはオブジェクトである必要があります。",
   "zh": "labelI18n 字段必须是对象。"
  },
  "limit 은 정수여야 합니다.": {
   "en": "limit must be an integer.",
   "es": "limit debe ser un entero.",
   "ja": "limit は整数である必要があります。",
   "zh": "limit 必须是整数。"
  },
  "loginOnly 필드는 불리언이어야 합니다.": {
   "en": "The loginOnly field must be a boolean.",
   "es": "El campo loginOnly debe ser un booleano.",
   "ja": "loginOnly フィールドはブール値である必要があります。",
   "zh": "loginOnly 字段必须是布尔值。"
  },
  "masking 은 객체여야 합니다.": {
   "en": "masking must be an object.",
   "es": "masking debe ser un objeto.",
   "ja": "masking はオブジェクトである必要があります。",
   "zh": "masking 必须是对象。"
  },
  "masking.columns[].name 이 필요합니다.": {
   "en": "masking.columns[].name is required.",
   "es": "Se requiere masking.columns[].name.",
   "ja": "masking.columns[].name が必要です。",
   "zh": "需要 masking.columns[].name。"
  },
  "maxAgeHours 는 1~2160 사이 정수입니다.": {
   "en": "maxAgeHours must be an integer between 1 and 2160.",
   "es": "maxAgeHours debe ser un entero entre 1 y 2160.",
   "ja": "maxAgeHoursは1~2160の整数である必要があります。",
   "zh": "maxAgeHours必须是1~2160之间的整数。"
  },
  "mcpHeaders 는 {이름: 값} 객체여야 합니다.": {
   "en": "mcpHeaders must be a {name: value} object.",
   "es": "mcpHeaders debe ser un objeto {nombre: valor}.",
   "ja": "mcpHeadersは{名前: 値}形式のオブジェクトである必要があります。",
   "zh": "mcpHeaders必须是{名称: 值}形式的对象。"
  },
  "members 의 항목은 객체여야 합니다.": {
   "en": "Each item in members must be an object.",
   "es": "Cada elemento de members debe ser un objeto.",
   "ja": "membersの各項目はオブジェクトである必要があります。",
   "zh": "members中的每一项都必须是对象。"
  },
  "members 필드는 1건 이상의 배열이어야 합니다.": {
   "en": "The members field must be an array with at least 1 item.",
   "es": "El campo members debe ser un arreglo con al menos 1 elemento.",
   "ja": "membersフィールドは1件以上の配列である必要があります。",
   "zh": "members字段必须是至少包含1项的数组。"
  },
  "memory 는 객체여야 합니다.": {
   "en": "memory must be an object.",
   "es": "memory debe ser un objeto.",
   "ja": "memoryはオブジェクトである必要があります。",
   "zh": "memory必须是对象。"
  },
  "memory.mode 가 auto 가 아닙니다.": {
   "en": "memory.mode is not auto.",
   "es": "memory.mode no es auto.",
   "ja": "memory.modeがautoではありません。",
   "zh": "memory.mode不是auto。"
  },
  "message 필드는 필수입니다.": {
   "en": "The message field is required.",
   "es": "El campo message es obligatorio.",
   "ja": "messageフィールドは必須です。",
   "zh": "message字段为必填项。"
  },
  "messages 는 비어 있지 않은 배열이어야 합니다.": {
   "en": "messages must be a non-empty array.",
   "es": "messages debe ser un arreglo no vacío.",
   "ja": "messagesは空でない配列である必要があります。",
   "zh": "messages必须是非空数组。"
  },
  "messages 에는 system 말고 다른 메시지가 하나 이상 있어야 합니다.": {
   "en": "messages must contain at least one message other than system.",
   "es": "messages debe contener al menos un mensaje distinto de system.",
   "ja": "messagesにはsystem以外のメッセージが1件以上必要です。",
   "zh": "messages中必须至少包含一条system以外的消息。"
  },
  "messages 의 role 은 system/user/assistant/tool 이어야 합니다.": {
   "en": "The role in messages must be one of system/user/assistant/tool.",
   "es": "El role en messages debe ser uno de system/user/assistant/tool.",
   "ja": "messagesのroleはsystem/user/assistant/toolのいずれかである必要があります。",
   "zh": "messages中的role必须是system/user/assistant/tool之一。"
  },
  "messages 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in messages must be an object.",
   "es": "Cada elemento de messages debe ser un objeto.",
   "ja": "messagesの各項目はオブジェクトである必要があります。",
   "zh": "messages中的每一项都必须是对象。"
  },
  "meta.contextType 은 ambiguous · disambiguated 중 하나입니다.": {
   "en": "meta.contextType must be one of ambiguous or disambiguated.",
   "es": "meta.contextType debe ser uno de ambiguous o disambiguated.",
   "ja": "meta.contextTypeはambiguousまたはdisambiguatedのいずれかです。",
   "zh": "meta.contextType必须是ambiguous或disambiguated之一。"
  },
  "metadata.name 이 필요합니다.": {
   "en": "metadata.name is required.",
   "es": "Se requiere metadata.name.",
   "ja": "metadata.nameが必要です。",
   "zh": "需要metadata.name。"
  },
  "mfe 필드는 비어 있을 수 없습니다.": {
   "en": "The mfe field cannot be empty.",
   "es": "El campo mfe no puede estar vacío.",
   "ja": "mfeフィールドは空にできません。",
   "zh": "mfe字段不能为空。"
  },
  "min 은 0~1 사이 비율이어야 합니다.": {
   "en": "min must be a ratio between 0 and 1.",
   "es": "min debe ser una proporción entre 0 y 1.",
   "ja": "minは0~1の比率である必要があります。",
   "zh": "min必须是0~1之间的比例。"
  },
  "minInstances 는 maxInstances 보다 클 수 없습니다.": {
   "en": "minInstances cannot be greater than maxInstances.",
   "es": "minInstances no puede ser mayor que maxInstances.",
   "ja": "minInstancesはmaxInstancesより大きくできません。",
   "zh": "minInstances不能大于maxInstances。"
  },
  "mode 는 append · replace 중 하나입니다.": {
   "en": "mode must be one of append or replace.",
   "es": "mode debe ser uno de append o replace.",
   "ja": "modeはappendまたはreplaceのいずれかです。",
   "zh": "mode必须是append或replace之一。"
  },
  "model 에 서빙 id 또는 이름을 주세요.": {
   "en": "Specify a serving id or name for model.",
   "es": "Indique un id o nombre de serving para model.",
   "ja": "modelにサービングIDまたは名前を指定してください。",
   "zh": "请为model指定服务ID或名称。"
  },
  "modelSource 값은 internal 또는 external 이어야 합니다.": {
   "en": "The modelSource value must be internal or external.",
   "es": "El valor de modelSource debe ser internal o external.",
   "ja": "modelSourceの値はinternalまたはexternalである必要があります。",
   "zh": "modelSource的值必须是internal或external。"
  },
  "modelSource 는 등록 후 변경할 수 없습니다.": {
   "en": "modelSource cannot be changed after registration.",
   "es": "modelSource no se puede cambiar después del registro.",
   "ja": "modelSourceは登録後に変更できません。",
   "zh": "modelSource在注册后不能更改。"
  },
  "modelType 필드는 필수입니다.": {
   "en": "The modelType field is required.",
   "es": "El campo modelType es obligatorio.",
   "ja": "modelTypeフィールドは必須です。",
   "zh": "modelType字段为必填项。"
  },
  "models 는 최소 1건이어야 합니다.": {
   "en": "models must contain at least 1 item.",
   "es": "models debe contener al menos 1 elemento.",
   "ja": "modelsは最低1件必要です。",
   "zh": "models至少需要1项。"
  },
  "models 에 존재하지 않는 모델 id 가 있습니다.": {
   "en": "models contains a model id that does not exist.",
   "es": "models contiene un id de modelo que no existe.",
   "ja": "modelsに存在しないモデルIDが含まれています。",
   "zh": "models中包含不存在的模型id。"
  },
  "models 에 존재하지 않는 모델 버전 id 가 있습니다.": {
   "en": "models contains a model version id that does not exist.",
   "es": "models contiene un id de versión de modelo que no existe.",
   "ja": "modelsに存在しないモデルバージョンIDが含まれています。",
   "zh": "models中包含不存在的模型版本id。"
  },
  "month 는 YYYY-MM 형식이어야 합니다.": {
   "en": "month must be in YYYY-MM format.",
   "es": "month debe tener el formato YYYY-MM.",
   "ja": "monthはYYYY-MM形式である必要があります。",
   "zh": "month必须为YYYY-MM格式。"
  },
  "monthlyTokens / monthlyCost / warnPercent 중 하나 이상을 보내세요(한도 해제는 세 값을 null 로).": {
   "en": "Send at least one of monthlyTokens / monthlyCost / warnPercent (to remove the limit, set all three to null).",
   "es": "Envíe al menos uno de monthlyTokens / monthlyCost / warnPercent (para quitar el límite, establezca los tres en null).",
   "ja": "monthlyTokens / monthlyCost / warnPercentのうち1つ以上を送信してください(上限を解除するには3つすべてをnullにします)。",
   "zh": "请至少发送monthlyTokens / monthlyCost / warnPercent中的一个(要取消限额,请将三个值都设为null)。"
  },
  "mountPath 는 루트가 아닌 절대 경로여야 합니다.": {
   "en": "mountPath must be an absolute path other than the root.",
   "es": "mountPath debe ser una ruta absoluta distinta de la raíz.",
   "ja": "mountPathはルート以外の絶対パスである必要があります。",
   "zh": "mountPath必须是非根目录的绝对路径。"
  },
  "mountPath 에 상위 경로 참조를 쓸 수 없습니다.": {
   "en": "mountPath cannot contain parent path references.",
   "es": "mountPath no puede contener referencias a rutas superiores.",
   "ja": "mountPathに上位パス参照は使用できません。",
   "zh": "mountPath中不能使用上级路径引用。"
  },
  "multipart 필드 file 이 필요합니다.": {
   "en": "The multipart field file is required.",
   "es": "Se requiere el campo multipart file.",
   "ja": "multipartフィールドfileが必要です。",
   "zh": "需要multipart字段file。"
  },
  "multipart/form-data 의 file 필드로 올립니다.": {
   "en": "Upload it using the file field of multipart/form-data.",
   "es": "Súbalo mediante el campo file de multipart/form-data.",
   "ja": "multipart/form-dataのfileフィールドでアップロードしてください。",
   "zh": "请通过multipart/form-data的file字段上传。"
  },
  "name · parentId · sortOrder · visible 중 하나 이상이 필요합니다.": {
   "en": "At least one of name, parentId, sortOrder, or visible is required.",
   "es": "Se requiere al menos uno de name, parentId, sortOrder o visible.",
   "ja": "name・parentId・sortOrder・visibleのうち1つ以上が必要です。",
   "zh": "name、parentId、sortOrder、visible中至少需要一个。"
  },
  "name 또는 description 중 하나는 있어야 합니다.": {
   "en": "Either name or description must be provided.",
   "es": "Debe proporcionarse name o description.",
   "ja": "nameまたはdescriptionのいずれかが必要です。",
   "zh": "name或description中必须提供一个。"
  },
  "name 은 비울 수 없습니다.": {
   "en": "name cannot be empty.",
   "es": "name no puede estar vacío.",
   "ja": "nameは空にできません。",
   "zh": "name不能为空。"
  },
  "name 이 필요합니다.": {
   "en": "name is required.",
   "es": "name es obligatorio.",
   "ja": "nameは必須です。",
   "zh": "name为必填项。"
  },
  "name 필드(문자열)가 필요합니다.": {
   "en": "The name field (string) is required.",
   "es": "Se requiere el campo name (cadena).",
   "ja": "nameフィールド(文字列)が必要です。",
   "zh": "需要name字段(字符串)。"
  },
  "name 필드는 문자열이어야 합니다.": {
   "en": "The name field must be a string.",
   "es": "El campo name debe ser una cadena.",
   "ja": "nameフィールドは文字列である必要があります。",
   "zh": "name字段必须是字符串。"
  },
  "name 필드는 비어 있을 수 없습니다.": {
   "en": "The name field cannot be empty.",
   "es": "El campo name no puede estar vacío.",
   "ja": "nameフィールドは空にできません。",
   "zh": "name字段不能为空。"
  },
  "name 필드는 비어 있지 않은 문자열이어야 합니다.": {
   "en": "The name field must be a non-empty string.",
   "es": "El campo name debe ser una cadena no vacía.",
   "ja": "nameフィールドは空でない文字列である必要があります。",
   "zh": "name字段必须是非空字符串。"
  },
  "name 필드는 필수입니다.": {
   "en": "The name field is required.",
   "es": "El campo name es obligatorio.",
   "ja": "nameフィールドは必須です。",
   "zh": "name字段为必填项。"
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
  "nodes 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in nodes must be an object.",
   "es": "Cada elemento de nodes debe ser un objeto.",
   "ja": "nodesの各項目はオブジェクトである必要があります。",
   "zh": "nodes中的每一项都必须是对象。"
  },
  "notifyUserIds 는 문자열 배열이어야 합니다.": {
   "en": "notifyUserIds must be an array of strings.",
   "es": "notifyUserIds debe ser un arreglo de cadenas.",
   "ja": "notifyUserIdsは文字列の配列である必要があります。",
   "zh": "notifyUserIds必须是字符串数组。"
  },
  "objectStorage 유형 데이터셋만 라벨링을 지원합니다.": {
   "en": "Only objectStorage type datasets support labeling.",
   "es": "Solo los conjuntos de datos de tipo objectStorage admiten etiquetado.",
   "ja": "objectStorageタイプのデータセットのみラベリングをサポートしています。",
   "zh": "仅objectStorage类型的数据集支持标注。"
  },
  "offset/limit 은 정수여야 합니다.": {
   "en": "offset/limit must be integers.",
   "es": "offset/limit deben ser enteros.",
   "ja": "offset/limitは整数である必要があります。",
   "zh": "offset/limit必须是整数。"
  },
  "offset/size 는 정수여야 합니다.": {
   "en": "offset/size must be integers.",
   "es": "offset/size deben ser enteros.",
   "ja": "offset/sizeは整数である必要があります。",
   "zh": "offset/size必须是整数。"
  },
  "op 는 max · min · abs-max 중 하나입니다.": {
   "en": "op must be one of max, min, or abs-max.",
   "es": "op debe ser uno de max, min o abs-max.",
   "ja": "opはmax・min・abs-maxのいずれかです。",
   "zh": "op必须是max、min、abs-max之一。"
  },
  "order 값은 asc 또는 desc 여야 합니다.": {
   "en": "The order value must be asc or desc.",
   "es": "El valor de order debe ser asc o desc.",
   "ja": "orderの値はascまたはdescである必要があります。",
   "zh": "order的值必须是asc或desc。"
  },
  "order 값이 저장 가능한 범위를 벗어났습니다.": {
   "en": "The order value is outside the storable range.",
   "es": "El valor de order está fuera del rango almacenable.",
   "ja": "orderの値が保存可能な範囲を超えています。",
   "zh": "order的值超出了可存储的范围。"
  },
  "order 필드는 정수여야 합니다.": {
   "en": "The order field must be an integer.",
   "es": "El campo order debe ser un entero.",
   "ja": "orderフィールドは整数である必要があります。",
   "zh": "order字段必须是整数。"
  },
  "overrides 는 객체여야 합니다.": {
   "en": "overrides must be an object.",
   "es": "overrides debe ser un objeto.",
   "ja": "overridesはオブジェクトである必要があります。",
   "zh": "overrides必须是对象。"
  },
  "page/size 는 정수여야 합니다.": {
   "en": "page/size must be integers.",
   "es": "page/size deben ser enteros.",
   "ja": "page/sizeは整数である必要があります。",
   "zh": "page/size必须是整数。"
  },
  "parameters 필드는 배열이어야 합니다.": {
   "en": "The parameters field must be an array.",
   "es": "El campo parameters debe ser un arreglo.",
   "ja": "parametersフィールドは配列である必要があります。",
   "zh": "parameters字段必须是数组。"
  },
  "parameters 항목은 객체여야 합니다.": {
   "en": "Each item in parameters must be an object.",
   "es": "Cada elemento de parameters debe ser un objeto.",
   "ja": "parametersの各項目はオブジェクトである必要があります。",
   "zh": "parameters中的每一项都必须是对象。"
  },
  "parameters[].key 는 대시를 걷어낸 뒤에도 비어 있을 수 없습니다.": {
   "en": "parameters[].key cannot be empty even after stripping dashes.",
   "es": "parameters[].key no puede quedar vacío ni siquiera después de quitar los guiones.",
   "ja": "parameters[].keyはダッシュを除いた後も空にできません。",
   "zh": "parameters[].key在去除短横线后也不能为空。"
  },
  "parameters[].value 필드는 문자열이어야 합니다.": {
   "en": "The parameters[].value field must be a string.",
   "es": "El campo parameters[].value debe ser una cadena.",
   "ja": "parameters[].valueフィールドは文字列である必要があります。",
   "zh": "parameters[].value字段必须是字符串。"
  },
  "parameters[].value 필드는 필수입니다.": {
   "en": "The parameters[].value field is required.",
   "es": "El campo parameters[].value es obligatorio.",
   "ja": "parameters[].valueフィールドは必須です。",
   "zh": "parameters[].value字段为必填项。"
  },
  "params 는 객체여야 합니다.": {
   "en": "params must be an object.",
   "es": "params debe ser un objeto.",
   "ja": "paramsはオブジェクトである必要があります。",
   "zh": "params必须是对象。"
  },
  "params 의 key 는 문자열이어야 합니다.": {
   "en": "The key in params must be a string.",
   "es": "La key en params debe ser una cadena.",
   "ja": "paramsのkeyは文字列である必要があります。",
   "zh": "params中的key必须是字符串。"
  },
  "params 의 value 는 문자열이어야 합니다.": {
   "en": "The value in params must be a string.",
   "es": "El value en params debe ser una cadena.",
   "ja": "paramsのvalueは文字列である必要があります。",
   "zh": "params中的value必须是字符串。"
  },
  "params 항목은 {key, value} 객체여야 합니다.": {
   "en": "Each params item must be a {key, value} object.",
   "es": "Cada elemento de params debe ser un objeto {key, value}.",
   "ja": "paramsの各項目は{key, value}オブジェクトである必要があります。",
   "zh": "params中的每一项都必须是{key, value}对象。"
  },
  "paramsSchema 는 배열이어야 합니다.": {
   "en": "paramsSchema must be an array.",
   "es": "paramsSchema debe ser un arreglo.",
   "ja": "paramsSchemaは配列である必要があります。",
   "zh": "paramsSchema必须是数组。"
  },
  "paramsSchema 의 key 는 100자를 넘을 수 없습니다.": {
   "en": "A key in paramsSchema cannot exceed 100 characters.",
   "es": "Una key en paramsSchema no puede superar los 100 caracteres.",
   "ja": "paramsSchemaのkeyは100文字を超えられません。",
   "zh": "paramsSchema中的key不能超过100个字符。"
  },
  "paramsSchema 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in paramsSchema must be an object.",
   "es": "Cada elemento de paramsSchema debe ser un objeto.",
   "ja": "paramsSchemaの各項目はオブジェクトである必要があります。",
   "zh": "paramsSchema中的每一项都必须是对象。"
  },
  "paramsSchema 항목에는 key 가 필요합니다.": {
   "en": "Each paramsSchema item requires a key.",
   "es": "Cada elemento de paramsSchema requiere una key.",
   "ja": "paramsSchemaの項目にはkeyが必要です。",
   "zh": "paramsSchema的每一项都需要key。"
  },
  "parentId 필드는 문자열이거나 null 이어야 합니다.": {
   "en": "The parentId field must be a string or null.",
   "es": "El campo parentId debe ser una cadena o null.",
   "ja": "parentIdフィールドは文字列またはnullである必要があります。",
   "zh": "parentId字段必须是字符串或null。"
  },
  "passThreshold 는 0~100 정수여야 합니다.": {
   "en": "passThreshold must be an integer between 0 and 100.",
   "es": "passThreshold debe ser un entero entre 0 y 100.",
   "ja": "passThresholdは0~100の整数である必要があります。",
   "zh": "passThreshold必须是0~100之间的整数。"
  },
  "password 필드는 문자열이어야 합니다.": {
   "en": "The password field must be a string.",
   "es": "El campo password debe ser una cadena.",
   "ja": "passwordフィールドは文字列である必要があります。",
   "zh": "password字段必须是字符串。"
  },
  "password 필드는 비어 있지 않은 문자열이어야 합니다.": {
   "en": "The password field must be a non-empty string.",
   "es": "El campo password debe ser una cadena no vacía.",
   "ja": "passwordフィールドは空でない文字列である必要があります。",
   "zh": "password字段必须是非空字符串。"
  },
  "password 필드는 필수입니다.": {
   "en": "The password field is required.",
   "es": "El campo password es obligatorio.",
   "ja": "passwordフィールドは必須です。",
   "zh": "password字段为必填项。"
  },
  "path 가 올바르지 않습니다.": {
   "en": "path is invalid.",
   "es": "path no es válido.",
   "ja": "pathが正しくありません。",
   "zh": "path无效。"
  },
  "path 가 필요합니다(상위 경로 참조 불가).": {
   "en": "path is required (parent path references are not allowed).",
   "es": "Se requiere path (no se permiten referencias a rutas superiores).",
   "ja": "pathが必要です(上位パス参照は不可)。",
   "zh": "需要path(不允许上级路径引用)。"
  },
  "path 가 필요합니다.": {
   "en": "path is required.",
   "es": "path es obligatorio.",
   "ja": "pathは必須です。",
   "zh": "path为必填项。"
  },
  "path 는 objectStorage 데이터셋에서만 쓸 수 있습니다.": {
   "en": "path can only be used with objectStorage datasets.",
   "es": "path solo se puede usar con conjuntos de datos objectStorage.",
   "ja": "pathはobjectStorageデータセットでのみ使用できます。",
   "zh": "path只能用于objectStorage数据集。"
  },
  "path 는 쿼리 파라미터를 제외한 화면 경로여야 합니다.": {
   "en": "path must be a screen path without query parameters.",
   "es": "path debe ser una ruta de pantalla sin parámetros de consulta.",
   "ja": "pathはクエリパラメータを除いた画面パスである必要があります。",
   "zh": "path必须是不含查询参数的页面路径。"
  },
  "path 는 프리픽스 기준 상대 경로(영문·숫자·._/-)여야 합니다.": {
   "en": "path must be a path relative to the prefix (letters, digits, ._/-).",
   "es": "path debe ser una ruta relativa al prefijo (letras, dígitos, ._/-).",
   "ja": "pathはプレフィックス基準の相対パス(英数字・._/-)である必要があります。",
   "zh": "path必须是相对于前缀的相对路径(字母、数字、._/-)。"
  },
  "path 는 프리픽스 아래의 상대 폴더여야 합니다.": {
   "en": "path must be a relative folder under the prefix.",
   "es": "path debe ser una carpeta relativa bajo el prefijo.",
   "ja": "pathはプレフィックス配下の相対フォルダである必要があります。",
   "zh": "path必须是前缀下的相对文件夹。"
  },
  "path 파라미터가 필요합니다.": {
   "en": "The path parameter is required.",
   "es": "Se requiere el parámetro path.",
   "ja": "pathパラメータが必要です。",
   "zh": "需要path参数。"
  },
  "path 파라미터가 하나 이상 필요합니다.": {
   "en": "At least one path parameter is required.",
   "es": "Se requiere al menos un parámetro path.",
   "ja": "pathパラメータが1つ以上必要です。",
   "zh": "至少需要一个path参数。"
  },
  "path 필드(문자열)가 필요합니다.": {
   "en": "The path field (string) is required.",
   "es": "Se requiere el campo path (cadena).",
   "ja": "pathフィールド(文字列)が必要です。",
   "zh": "需要path字段(字符串)。"
  },
  "payload 가 필요합니다.": {
   "en": "payload is required.",
   "es": "Se requiere payload.",
   "ja": "payloadが必要です。",
   "zh": "需要payload。"
  },
  "payload 는 JSON 객체여야 합니다.": {
   "en": "payload must be a JSON object.",
   "es": "payload debe ser un objeto JSON.",
   "ja": "payloadはJSONオブジェクトである必要があります。",
   "zh": "payload必须是JSON对象。"
  },
  "payload.csv.delimiter 는 한 글자여야 합니다.": {
   "en": "payload.csv.delimiter must be a single character.",
   "es": "payload.csv.delimiter debe ser un solo carácter.",
   "ja": "payload.csv.delimiterは1文字である必要があります。",
   "zh": "payload.csv.delimiter必须是单个字符。"
  },
  "payload.csv.text(CSV 본문)가 필요합니다.": {
   "en": "payload.csv.text (the CSV content) is required.",
   "es": "Se requiere payload.csv.text (contenido CSV).",
   "ja": "payload.csv.text(CSV本文)が必要です。",
   "zh": "需要payload.csv.text(CSV正文)。"
  },
  "payload.spec(데이터 규격 JSON 객체)이 필요합니다.": {
   "en": "payload.spec (a data specification JSON object) is required.",
   "es": "Se requiere payload.spec (objeto JSON de especificación de datos).",
   "ja": "payload.spec(データ仕様のJSONオブジェクト)が必要です。",
   "zh": "需要payload.spec(数据规格JSON对象)。"
  },
  "period 는 YYYY-MM 형식이어야 합니다.": {
   "en": "period must be in YYYY-MM format.",
   "es": "period debe tener el formato YYYY-MM.",
   "ja": "periodはYYYY-MM形式である必要があります。",
   "zh": "period必须为YYYY-MM格式。"
  },
  "permissionKeys 는 문자열 배열이어야 합니다.": {
   "en": "permissionKeys must be an array of strings.",
   "es": "permissionKeys debe ser un arreglo de cadenas.",
   "ja": "permissionKeysは文字列の配列である必要があります。",
   "zh": "permissionKeys必须是字符串数组。"
  },
  "pipeline 은 이 엔드포인트로 수정할 수 없습니다. PUT /cis/{ciId}/pipeline 을 사용하세요.": {
   "en": "pipeline cannot be modified through this endpoint. Use PUT /cis/{ciId}/pipeline.",
   "es": "pipeline no se puede modificar con este endpoint. Use PUT /cis/{ciId}/pipeline.",
   "ja": "pipelineはこのエンドポイントでは変更できません。PUT /cis/{ciId}/pipelineを使用してください。",
   "zh": "pipeline不能通过此端点修改。请使用PUT /cis/{ciId}/pipeline。"
  },
  "podConfig 는 객체여야 합니다.": {
   "en": "podConfig must be an object.",
   "es": "podConfig debe ser un objeto.",
   "ja": "podConfigはオブジェクトである必要があります。",
   "zh": "podConfig必须是对象。"
  },
  "podConfig.taskConfigs 는 {taskId: 설정} 객체여야 합니다(최대 100).": {
   "en": "podConfig.taskConfigs must be a {taskId: config} object (up to 100).",
   "es": "podConfig.taskConfigs debe ser un objeto {taskId: configuración} (máximo 100).",
   "ja": "podConfig.taskConfigsは{taskId: 設定}オブジェクトである必要があります(最大100)。",
   "zh": "podConfig.taskConfigs必须是{taskId: 配置}对象(最多100个)。"
  },
  "podConfig.taskConfigs 의 taskId 가 올바르지 않습니다.": {
   "en": "A taskId in podConfig.taskConfigs is invalid.",
   "es": "Un taskId en podConfig.taskConfigs no es válido.",
   "ja": "podConfig.taskConfigsのtaskIdが正しくありません。",
   "zh": "podConfig.taskConfigs中的taskId无效。"
  },
  "podConfig.taskConfigs 의 값은 객체여야 합니다.": {
   "en": "Values in podConfig.taskConfigs must be objects.",
   "es": "Los valores de podConfig.taskConfigs deben ser objetos.",
   "ja": "podConfig.taskConfigsの値はオブジェクトである必要があります。",
   "zh": "podConfig.taskConfigs中的值必须是对象。"
  },
  "podConfig.volumes 에 같은 PVC 또는 같은 마운트 경로가 중복됩니다.": {
   "en": "podConfig.volumes contains duplicate PVCs or duplicate mount paths.",
   "es": "podConfig.volumes contiene PVC o rutas de montaje duplicados.",
   "ja": "podConfig.volumesに同じPVCまたは同じマウントパスが重複しています。",
   "zh": "podConfig.volumes中存在重复的PVC或重复的挂载路径。"
  },
  "podConfig.volumes 의 항목은 객체여야 합니다.": {
   "en": "Each item in podConfig.volumes must be an object.",
   "es": "Cada elemento de podConfig.volumes debe ser un objeto.",
   "ja": "podConfig.volumesの各項目はオブジェクトである必要があります。",
   "zh": "podConfig.volumes中的每一项都必须是对象。"
  },
  "port 는 1~65535 사이의 정수여야 합니다.": {
   "en": "port must be an integer between 1 and 65535.",
   "es": "port debe ser un entero entre 1 y 65535.",
   "ja": "portは1~65535の整数である必要があります。",
   "zh": "port必须是1~65535之间的整数。"
  },
  "ports 항목에 port 가 필요합니다.": {
   "en": "Each ports item requires a port.",
   "es": "Cada elemento de ports requiere un port.",
   "ja": "portsの項目にはportが必要です。",
   "zh": "ports的每一项都需要port。"
  },
  "positions 객체가 필요합니다.": {
   "en": "A positions object is required.",
   "es": "Se requiere un objeto positions.",
   "ja": "positionsオブジェクトが必要です。",
   "zh": "需要positions对象。"
  },
  "profileId 가 올바르지 않습니다.": {
   "en": "profileId is invalid.",
   "es": "profileId no es válido.",
   "ja": "profileIdが正しくありません。",
   "zh": "profileId无效。"
  },
  "profileImage 필드는 문자열이어야 합니다.": {
   "en": "The profileImage field must be a string.",
   "es": "El campo profileImage debe ser una cadena.",
   "ja": "profileImageフィールドは文字列である必要があります。",
   "zh": "profileImage字段必须是字符串。"
  },
  "program 은 {image, entry} 객체여야 합니다.": {
   "en": "program must be an {image, entry} object.",
   "es": "program debe ser un objeto {image, entry}.",
   "ja": "programは{image, entry}オブジェクトである必要があります。",
   "zh": "program必须是{image, entry}对象。"
  },
  "program.config 는 4000자까지의 객체여야 합니다.": {
   "en": "program.config must be an object of up to 4000 characters.",
   "es": "program.config debe ser un objeto de hasta 4000 caracteres.",
   "ja": "program.configは4000文字までのオブジェクトである必要があります。",
   "zh": "program.config必须是不超过4000个字符的对象。"
  },
  "program.entry 는 'pkg.module:function' 모양이어야 합니다.": {
   "en": "program.entry must be in the form 'pkg.module:function'.",
   "es": "program.entry debe tener el formato 'pkg.module:function'.",
   "ja": "program.entryは'pkg.module:function'の形式である必要があります。",
   "zh": "program.entry必须为'pkg.module:function'形式。"
  },
  "projectId 가 필요합니다 — 환경을 쓸 프로젝트를 고르세요.": {
   "en": "projectId is required — select the project that will use the environment.",
   "es": "Se requiere projectId: seleccione el proyecto que usará el entorno.",
   "ja": "projectIdが必要です — 環境を使用するプロジェクトを選択してください。",
   "zh": "需要projectId — 请选择将使用该环境的项目。"
  },
  "projectId 는 64자 이하 문자열이어야 합니다.": {
   "en": "projectId must be a string of 64 characters or fewer.",
   "es": "projectId debe ser una cadena de 64 caracteres o menos.",
   "ja": "projectIdは64文字以下の文字列である必要があります。",
   "zh": "projectId必须是不超过64个字符的字符串。"
  },
  "projectId 는 64자 이하여야 합니다.": {
   "en": "projectId must be 64 characters or fewer.",
   "es": "projectId debe tener 64 caracteres o menos.",
   "ja": "projectIdは64文字以下である必要があります。",
   "zh": "projectId不能超过64个字符。"
  },
  "projectId 는 등록 시에만 지정할 수 있고 이후 변경할 수 없습니다.": {
   "en": "projectId can only be specified at registration and cannot be changed afterward.",
   "es": "projectId solo se puede especificar en el registro y no se puede cambiar después.",
   "ja": "projectIdは登録時にのみ指定でき、その後は変更できません。",
   "zh": "projectId只能在注册时指定,之后不能更改。"
  },
  "projectId 에 해당하는 프로젝트가 없습니다.": {
   "en": "No project matches the projectId.",
   "es": "No hay ningún proyecto que coincida con projectId.",
   "ja": "projectIdに該当するプロジェクトがありません。",
   "zh": "没有与projectId对应的项目。"
  },
  "projectId 필드는 비어 있지 않은 문자열이어야 합니다.": {
   "en": "The projectId field must be a non-empty string.",
   "es": "El campo projectId debe ser una cadena no vacía.",
   "ja": "projectIdフィールドは空でない文字列である必要があります。",
   "zh": "projectId字段必须是非空字符串。"
  },
  "prompt 필드는 문자열이어야 합니다.": {
   "en": "The prompt field must be a string.",
   "es": "El campo prompt debe ser una cadena.",
   "ja": "promptフィールドは文字列である必要があります。",
   "zh": "prompt字段必须是字符串。"
  },
  "prompt 필드는 비어 있을 수 없습니다.": {
   "en": "The prompt field cannot be empty.",
   "es": "El campo prompt no puede estar vacío.",
   "ja": "promptフィールドは空にできません。",
   "zh": "prompt字段不能为空。"
  },
  "prompt 필드는 필수입니다.": {
   "en": "The prompt field is required.",
   "es": "El campo prompt es obligatorio.",
   "ja": "promptフィールドは必須です。",
   "zh": "prompt字段为必填项。"
  },
  "promptTemplate 은 8000자 이하 문자열이어야 합니다.": {
   "en": "promptTemplate must be a string of 8000 characters or fewer.",
   "es": "promptTemplate debe ser una cadena de 8000 caracteres o menos.",
   "ja": "promptTemplateは8000文字以下の文字列である必要があります。",
   "zh": "promptTemplate必须是不超过8000个字符的字符串。"
  },
  "purpose (반출 목적)": {
   "en": "purpose (export purpose)",
   "es": "purpose (finalidad de la exportación)",
   "ja": "purpose(持ち出し目的)",
   "zh": "purpose(导出用途)"
  },
  "quantity 는 1 이상이어야 합니다.": {
   "en": "quantity must be 1 or greater.",
   "es": "quantity debe ser 1 o mayor.",
   "ja": "quantityは1以上である必要があります。",
   "zh": "quantity必须大于等于1。"
  },
  "quantity 는 숫자여야 합니다.": {
   "en": "quantity must be a number.",
   "es": "quantity debe ser un número.",
   "ja": "quantityは数値である必要があります。",
   "zh": "quantity必须是数字。"
  },
  "quantity 는 정수여야 합니다(정본 컬럼이 INT 입니다).": {
   "en": "quantity must be an integer (the canonical column is INT).",
   "es": "quantity debe ser un entero (la columna canónica es INT).",
   "ja": "quantityは整数である必要があります(正本カラムがINTです)。",
   "zh": "quantity必须是整数(正本列为INT)。"
  },
  "query 가 필요합니다(예: ERROR OR Traceback).": {
   "en": "query is required (e.g., ERROR OR Traceback).",
   "es": "Se requiere query (p. ej., ERROR OR Traceback).",
   "ja": "queryが必要です(例: ERROR OR Traceback)。",
   "zh": "需要query(例如:ERROR OR Traceback)。"
  },
  "query 가 필요합니다.": {
   "en": "query is required.",
   "es": "query es obligatorio.",
   "ja": "queryは必須です。",
   "zh": "query为必填项。"
  },
  "query 파라미터는 비어 있을 수 없습니다.": {
   "en": "The query parameter cannot be empty.",
   "es": "El parámetro query no puede estar vacío.",
   "ja": "queryパラメータは空にできません。",
   "zh": "query参数不能为空。"
  },
  "query 파라미터는 필수입니다.": {
   "en": "The query parameter is required.",
   "es": "El parámetro query es obligatorio.",
   "ja": "queryパラメータは必須です。",
   "zh": "query参数为必填项。"
  },
  "rangesEntryId 는 기준범위 항목이어야 합니다.": {
   "en": "rangesEntryId must be a reference range entry.",
   "es": "rangesEntryId debe ser una entrada de rango de referencia.",
   "ja": "rangesEntryIdは基準範囲の項目である必要があります。",
   "zh": "rangesEntryId必须是参考范围条目。"
  },
  "rateLimit 은 객체여야 합니다.": {
   "en": "rateLimit must be an object.",
   "es": "rateLimit debe ser un objeto.",
   "ja": "rateLimitはオブジェクトである必要があります。",
   "zh": "rateLimit必须是对象。"
  },
  "rateLimit 필드는 객체여야 합니다.": {
   "en": "The rateLimit field must be an object.",
   "es": "El campo rateLimit debe ser un objeto.",
   "ja": "rateLimitフィールドはオブジェクトである必要があります。",
   "zh": "rateLimit字段必须是对象。"
  },
  "rateLimit.limit · windowSeconds 는 정수입니다.": {
   "en": "rateLimit.limit and windowSeconds must be integers.",
   "es": "rateLimit.limit y windowSeconds deben ser enteros.",
   "ja": "rateLimit.limitとwindowSecondsは整数です。",
   "zh": "rateLimit.limit和windowSeconds必须是整数。"
  },
  "rateLimit.per 는 actor · agent · all 중 하나입니다.": {
   "en": "rateLimit.per must be one of actor, agent, or all.",
   "es": "rateLimit.per debe ser uno de actor, agent o all.",
   "ja": "rateLimit.perはactor・agent・allのいずれかです。",
   "zh": "rateLimit.per必须是actor、agent、all之一。"
  },
  "readOnly 는 불리언이어야 합니다.": {
   "en": "readOnly must be a boolean.",
   "es": "readOnly debe ser un booleano.",
   "ja": "readOnlyは真偽値である必要があります。",
   "zh": "readOnly必须是布尔值。"
  },
  "recipe 는 작업 폴더 안의 recipe.json 경로입니다.": {
   "en": "recipe is the path to recipe.json inside the working folder.",
   "es": "recipe es la ruta a recipe.json dentro de la carpeta de trabajo.",
   "ja": "recipeは作業フォルダ内のrecipe.jsonのパスです。",
   "zh": "recipe是工作文件夹内recipe.json的路径。"
  },
  "redirectUri 는 http(s) 주소여야 합니다.": {
   "en": "redirectUri must be an http(s) address.",
   "es": "redirectUri debe ser una dirección http(s).",
   "ja": "redirectUriはhttp(s)アドレスである必要があります。",
   "zh": "redirectUri必须是http(s)地址。"
  },
  "redirect_uri 가 처음 요청과 다릅니다.": {
   "en": "redirect_uri differs from the original request.",
   "es": "redirect_uri difiere de la solicitud original.",
   "ja": "redirect_uriが最初のリクエストと異なります。",
   "zh": "redirect_uri与最初的请求不一致。"
  },
  "redirect_uri 가 허용되지 않습니다.": {
   "en": "redirect_uri is not allowed.",
   "es": "redirect_uri no está permitido.",
   "ja": "redirect_uriは許可されていません。",
   "zh": "不允许使用该redirect_uri。"
  },
  "ref 가 너무 깁니다.": {
   "en": "ref is too long.",
   "es": "ref es demasiado largo.",
   "ja": "refが長すぎます。",
   "zh": "ref过长。"
  },
  "repoUrl 은 https://host/owner/repo 형태여야 합니다.": {
   "en": "repoUrl must be in the form https://host/owner/repo.",
   "es": "repoUrl debe tener el formato https://host/owner/repo.",
   "ja": "repoUrlはhttps://host/owner/repoの形式である必要があります。",
   "zh": "repoUrl必须为https://host/owner/repo形式。"
  },
  "requiredResources 항목에 amount 가 필요합니다.": {
   "en": "Each requiredResources item requires an amount.",
   "es": "Cada elemento de requiredResources requiere un amount.",
   "ja": "requiredResourcesの項目にはamountが必要です。",
   "zh": "requiredResources的每一项都需要amount。"
  },
  "rerankMode 는 weighted · rerank 중 하나입니다.": {
   "en": "rerankMode must be one of weighted or rerank.",
   "es": "rerankMode debe ser uno de weighted o rerank.",
   "ja": "rerankModeはweightedまたはrerankのいずれかです。",
   "zh": "rerankMode必须是weighted或rerank之一。"
  },
  "rerankModel 은 서빙 id 문자열입니다.": {
   "en": "rerankModel must be a serving id string.",
   "es": "rerankModel debe ser una cadena con un id de serving.",
   "ja": "rerankModelはサービングID文字列である必要があります。",
   "zh": "rerankModel必须是服务id字符串。"
  },
  "resourceCatalogItemId 에 해당하는 리소스 카탈로그 항목이 없습니다.": {
   "en": "No resource catalog item matches resourceCatalogItemId.",
   "es": "No hay ningún elemento del catálogo de recursos que coincida con resourceCatalogItemId.",
   "ja": "resourceCatalogItemIdに該当するリソースカタログ項目がありません。",
   "zh": "没有与resourceCatalogItemId对应的资源目录项。"
  },
  "resourceConfigId 는 문자열이어야 합니다.": {
   "en": "resourceConfigId must be a string.",
   "es": "resourceConfigId debe ser una cadena.",
   "ja": "resourceConfigIdは文字列である必要があります。",
   "zh": "resourceConfigId必须是字符串。"
  },
  "resourceMode 가 manual 이면 cpuRequest 와 memoryRequest 를 입력해야 합니다.": {
   "en": "If resourceMode is manual, cpuRequest and memoryRequest must be provided.",
   "es": "Si resourceMode es manual, debe indicar cpuRequest y memoryRequest.",
   "ja": "resourceModeがmanualの場合、cpuRequestとmemoryRequestを入力する必要があります。",
   "zh": "如果resourceMode为manual,则必须填写cpuRequest和memoryRequest。"
  },
  "response_type 은 code 만 지원합니다.": {
   "en": "response_type only supports code.",
   "es": "response_type solo admite code.",
   "ja": "response_typeはcodeのみサポートしています。",
   "zh": "response_type仅支持code。"
  },
  "restart 는 boolean 이어야 합니다.": {
   "en": "restart must be a boolean.",
   "es": "restart debe ser un booleano.",
   "ja": "restartは真偽値である必要があります。",
   "zh": "restart必须是布尔值。"
  },
  "retrievalMethod 는 vector · fulltext · hybrid 중 하나입니다.": {
   "en": "retrievalMethod must be one of vector, fulltext, or hybrid.",
   "es": "retrievalMethod debe ser uno de vector, fulltext o hybrid.",
   "ja": "retrievalMethodはvector・fulltext・hybridのいずれかです。",
   "zh": "retrievalMethod必须是vector、fulltext、hybrid之一。"
  },
  "reviewed 는 boolean 이어야 합니다.": {
   "en": "reviewed must be a boolean.",
   "es": "reviewed debe ser un booleano.",
   "ja": "reviewedは真偽値である必要があります。",
   "zh": "reviewed必须是布尔值。"
  },
  "roleIds 의 항목은 비어 있지 않은 문자열이어야 합니다.": {
   "en": "Items in roleIds must be non-empty strings.",
   "es": "Los elementos de roleIds deben ser cadenas no vacías.",
   "ja": "roleIdsの項目は空でない文字列である必要があります。",
   "zh": "roleIds中的项必须是非空字符串。"
  },
  "roleIds 필드는 문자열 배열이어야 합니다.": {
   "en": "The roleIds field must be an array of strings.",
   "es": "El campo roleIds debe ser un arreglo de cadenas.",
   "ja": "roleIdsフィールドは文字列の配列である必要があります。",
   "zh": "roleIds字段必须是字符串数组。"
  },
  "roleIds 필드는 배열이어야 합니다.": {
   "en": "The roleIds field must be an array.",
   "es": "El campo roleIds debe ser un arreglo.",
   "ja": "roleIdsフィールドは配列である必要があります。",
   "zh": "roleIds字段必须是数组。"
  },
  "roleIds 항목은 비어 있지 않은 문자열이어야 합니다.": {
   "en": "Items in roleIds must be non-empty strings.",
   "es": "Los elementos de roleIds deben ser cadenas no vacías.",
   "ja": "roleIdsの項目は空でない文字列である必要があります。",
   "zh": "roleIds中的项必须是非空字符串。"
  },
  "round-robin 전략의 대상에는 역할(role)을 지정할 수 없습니다.": {
   "en": "A role cannot be specified for targets of the round-robin strategy.",
   "es": "No se puede especificar un rol (role) para los destinos de la estrategia round-robin.",
   "ja": "round-robin戦略の対象にはロール(role)を指定できません。",
   "zh": "round-robin策略的目标不能指定角色(role)。"
  },
  "routeType 은 'subdomain' 또는 'subpath' 여야 합니다.": {
   "en": "routeType must be 'subdomain' or 'subpath'.",
   "es": "routeType debe ser 'subdomain' o 'subpath'.",
   "ja": "routeTypeは'subdomain'または'subpath'である必要があります。",
   "zh": "routeType必须是'subdomain'或'subpath'。"
  },
  "routing 은 auto / internal / public 중 하나여야 합니다.": {
   "en": "routing must be one of auto / internal / public.",
   "es": "routing debe ser uno de auto / internal / public.",
   "ja": "routingはauto / internal / publicのいずれかである必要があります。",
   "zh": "routing必须是auto / internal / public之一。"
  },
  "rules 는 배열이어야 합니다.": {
   "en": "rules must be an array.",
   "es": "rules debe ser un arreglo.",
   "ja": "rulesは配列である必要があります。",
   "zh": "rules必须是数组。"
  },
  "rules.bannedWords.action 은 block 또는 mask 여야 합니다.": {
   "en": "rules.bannedWords.action must be block or mask.",
   "es": "rules.bannedWords.action debe ser block o mask.",
   "ja": "rules.bannedWords.actionはblockまたはmaskである必要があります。",
   "zh": "rules.bannedWords.action必须是block或mask。"
  },
  "rules.pii.action 은 mask 또는 block 이어야 합니다.": {
   "en": "rules.pii.action must be mask or block.",
   "es": "rules.pii.action debe ser mask o block.",
   "ja": "rules.pii.actionはmaskまたはblockである必要があります。",
   "zh": "rules.pii.action必须是mask或block。"
  },
  "run 을 찾을 수 없습니다.": {
   "en": "Run not found.",
   "es": "No se encontró el run.",
   "ja": "runが見つかりません。",
   "zh": "未找到run。"
  },
  "runConfig 는 객체여야 합니다.": {
   "en": "runConfig must be an object.",
   "es": "runConfig debe ser un objeto.",
   "ja": "runConfigはオブジェクトである必要があります。",
   "zh": "runConfig必须是对象。"
  },
  "runConfig.maxOutputTokens 는 1 ~ 64000 사이 정수여야 합니다.": {
   "en": "runConfig.maxOutputTokens must be an integer between 1 and 64000.",
   "es": "runConfig.maxOutputTokens debe ser un entero entre 1 y 64000.",
   "ja": "runConfig.maxOutputTokensは1~64000の整数である必要があります。",
   "zh": "runConfig.maxOutputTokens必须是1~64000之间的整数。"
  },
  "runConfig.mutatingTools 는 도구 이름 배열(64개까지)이어야 합니다.": {
   "en": "runConfig.mutatingTools must be an array of tool names (up to 64).",
   "es": "runConfig.mutatingTools debe ser un arreglo de nombres de herramientas (máximo 64).",
   "ja": "runConfig.mutatingToolsはツール名の配列(最大64個)である必要があります。",
   "zh": "runConfig.mutatingTools必须是工具名称数组(最多64个)。"
  },
  "runConfig.toolMode 는 native 또는 json 이어야 합니다.": {
   "en": "runConfig.toolMode must be native or json.",
   "es": "runConfig.toolMode debe ser native o json.",
   "ja": "runConfig.toolModeはnativeまたはjsonである必要があります。",
   "zh": "runConfig.toolMode必须是native或json。"
  },
  "runConfig.units.arguments 는 객체여야 합니다.": {
   "en": "runConfig.units.arguments must be an object.",
   "es": "runConfig.units.arguments debe ser un objeto.",
   "ja": "runConfig.units.argumentsはオブジェクトである必要があります。",
   "zh": "runConfig.units.arguments必须是对象。"
  },
  "runConfig.units.items 의 각 항목에는 prompt 가 필요합니다.": {
   "en": "Each item in runConfig.units.items requires a prompt.",
   "es": "Cada elemento de runConfig.units.items requiere un prompt.",
   "ja": "runConfig.units.itemsの各項目にはpromptが必要です。",
   "zh": "runConfig.units.items的每一项都需要prompt。"
  },
  "runConfig.units.source 는 none · static · tool 중 하나여야 합니다.": {
   "en": "runConfig.units.source must be one of none, static, or tool.",
   "es": "runConfig.units.source debe ser uno de none, static o tool.",
   "ja": "runConfig.units.sourceはnone・static・toolのいずれかである必要があります。",
   "zh": "runConfig.units.source必须是none、static、tool之一。"
  },
  "runConfig.units.tool 에 단위 목록을 돌려주는 도구 이름이 필요합니다.": {
   "en": "runConfig.units.tool requires the name of a tool that returns the list of units.",
   "es": "runConfig.units.tool requiere el nombre de una herramienta que devuelva la lista de unidades.",
   "ja": "runConfig.units.toolには単位の一覧を返すツール名が必要です。",
   "zh": "runConfig.units.tool需要返回单元列表的工具名称。"
  },
  "runId 가 올바르지 않습니다.": {
   "en": "runId is invalid.",
   "es": "runId no es válido.",
   "ja": "runIdが正しくありません。",
   "zh": "runId无效。"
  },
  "runId 는 영문 · 숫자 · - 64자까지입니다.": {
   "en": "runId allows letters, digits, and - up to 64 characters.",
   "es": "runId admite letras, dígitos y - hasta 64 caracteres.",
   "ja": "runIdは英字・数字・-で64文字までです。",
   "zh": "runId只能包含字母、数字和-,最多64个字符。"
  },
  "runtimeId 에 해당하는 런타임이 없습니다.": {
   "en": "No runtime matches runtimeId.",
   "es": "No hay ningún runtime que coincida con runtimeId.",
   "ja": "runtimeIdに該当するランタイムがありません。",
   "zh": "没有与runtimeId对应的运行时。"
  },
  "runtimeProjectId 는 문자열이어야 합니다.": {
   "en": "runtimeProjectId must be a string.",
   "es": "runtimeProjectId debe ser una cadena.",
   "ja": "runtimeProjectIdは文字列である必要があります。",
   "zh": "runtimeProjectId必须是字符串。"
  },
  "scheduleMinutes 는 정수(분)여야 합니다.": {
   "en": "scheduleMinutes must be an integer (minutes).",
   "es": "scheduleMinutes debe ser un entero (minutos).",
   "ja": "scheduleMinutesは整数(分)である必要があります。",
   "zh": "scheduleMinutes必须是整数(分钟)。"
  },
  "schema 필드는 비어 있을 수 없습니다.": {
   "en": "The schema field cannot be empty.",
   "es": "El campo schema no puede estar vacío.",
   "ja": "schemaフィールドは空にできません。",
   "zh": "schema字段不能为空。"
  },
  "scope 는 project 또는 user 입니다.": {
   "en": "scope must be project or user.",
   "es": "scope debe ser project o user.",
   "ja": "scopeはprojectまたはuserです。",
   "zh": "scope必须是project或user。"
  },
  "scope 를 지정하면 scopeUserId 도 필요합니다.": {
   "en": "If scope is specified, scopeUserId is also required.",
   "es": "Si se especifica scope, también se requiere scopeUserId.",
   "ja": "scopeを指定する場合はscopeUserIdも必要です。",
   "zh": "指定scope时,还需要scopeUserId。"
  },
  "scopeId 가 올바르지 않습니다.": {
   "en": "scopeId is invalid.",
   "es": "scopeId no es válido.",
   "ja": "scopeIdが正しくありません。",
   "zh": "scopeId无效。"
  },
  "scoreThreshold 는 숫자입니다.": {
   "en": "scoreThreshold must be a number.",
   "es": "scoreThreshold debe ser un número.",
   "ja": "scoreThresholdは数値である必要があります。",
   "zh": "scoreThreshold必须是数字。"
  },
  "scoreThresholdEnabled 는 boolean 입니다.": {
   "en": "scoreThresholdEnabled must be a boolean.",
   "es": "scoreThresholdEnabled debe ser un booleano.",
   "ja": "scoreThresholdEnabledは真偽値である必要があります。",
   "zh": "scoreThresholdEnabled必须是布尔值。"
  },
  "search 가 너무 깁니다.": {
   "en": "search is too long.",
   "es": "search es demasiado largo.",
   "ja": "searchが長すぎます。",
   "zh": "search过长。"
  },
  "searchSpace 는 최소 1개여야 합니다.": {
   "en": "searchSpace must have at least 1 item.",
   "es": "searchSpace debe tener al menos 1 elemento.",
   "ja": "searchSpaceは最低1つ必要です。",
   "zh": "searchSpace至少需要1项。"
  },
  "secret 필드는 불리언이어야 합니다.": {
   "en": "The secret field must be a boolean.",
   "es": "El campo secret debe ser un booleano.",
   "ja": "secretフィールドは真偽値である必要があります。",
   "zh": "secret字段必须是布尔值。"
  },
  "secretKey 는 문자열이어야 합니다.": {
   "en": "secretKey must be a string.",
   "es": "secretKey debe ser una cadena.",
   "ja": "secretKeyは文字列である必要があります。",
   "zh": "secretKey必须是字符串。"
  },
  "servingId 가 필요합니다.": {
   "en": "servingId is required.",
   "es": "servingId es obligatorio.",
   "ja": "servingIdは必須です。",
   "zh": "servingId为必填项。"
  },
  "servingIds 의 각 항목은 비어 있지 않은 문자열이어야 합니다.": {
   "en": "Each item in servingIds must be a non-empty string.",
   "es": "Cada elemento de servingIds debe ser una cadena no vacía.",
   "ja": "servingIdsの各項目は空でない文字列である必要があります。",
   "zh": "servingIds中的每一项都必须是非空字符串。"
  },
  "servingIds 필드는 배열이어야 합니다.": {
   "en": "The servingIds field must be an array.",
   "es": "El campo servingIds debe ser un arreglo.",
   "ja": "servingIdsフィールドは配列である必要があります。",
   "zh": "servingIds字段必须是数组。"
  },
  "servingIds 필드는 필수입니다.": {
   "en": "The servingIds field is required.",
   "es": "El campo servingIds es obligatorio.",
   "ja": "servingIdsフィールドは必須です。",
   "zh": "servingIds字段为必填项。"
  },
  "shareType 은 private 또는 shared 여야 합니다.": {
   "en": "shareType must be private or shared.",
   "es": "shareType debe ser private o shared.",
   "ja": "shareTypeはprivateまたはsharedである必要があります。",
   "zh": "shareType必须是private或shared。"
  },
  "shareType 필드는 필수입니다.": {
   "en": "The shareType field is required.",
   "es": "El campo shareType es obligatorio.",
   "ja": "shareTypeフィールドは必須です。",
   "zh": "shareType字段为必填项。"
  },
  "since 는 ISO 8601 시각이어야 합니다.": {
   "en": "since must be an ISO 8601 timestamp.",
   "es": "since debe ser una marca de tiempo ISO 8601.",
   "ja": "sinceはISO 8601形式の日時である必要があります。",
   "zh": "since必须是ISO 8601时间。"
  },
  "since 는 ISO8601 시각이어야 합니다.": {
   "en": "since must be an ISO8601 timestamp.",
   "es": "since debe ser una marca de tiempo ISO8601.",
   "ja": "sinceはISO8601形式の日時である必要があります。",
   "zh": "since必须是ISO8601时间。"
  },
  "since/until 은 ISO 8601 date-time 이어야 합니다.": {
   "en": "since/until must be ISO 8601 date-time values.",
   "es": "since/until deben ser valores date-time ISO 8601.",
   "ja": "since/untilはISO 8601のdate-timeである必要があります。",
   "zh": "since/until必须是ISO 8601 date-time。"
  },
  "size 는 0 이상의 정수(바이트)여야 합니다.": {
   "en": "size must be an integer of 0 or greater (bytes).",
   "es": "size debe ser un entero mayor o igual que 0 (bytes).",
   "ja": "sizeは0以上の整数(バイト)である必要があります。",
   "zh": "size必须是大于等于0的整数(字节)。"
  },
  "size 는 정수여야 합니다.": {
   "en": "size must be an integer.",
   "es": "size debe ser un entero.",
   "ja": "sizeは整数である必要があります。",
   "zh": "size必须是整数。"
  },
  "sourceDatasetId 가 필요합니다.": {
   "en": "sourceDatasetId is required.",
   "es": "sourceDatasetId es obligatorio.",
   "ja": "sourceDatasetIdは必須です。",
   "zh": "sourceDatasetId为必填项。"
  },
  "sourceGitUrl 은 http(s) 주소여야 합니다.": {
   "en": "sourceGitUrl must be an http(s) address.",
   "es": "sourceGitUrl debe ser una dirección http(s).",
   "ja": "sourceGitUrlはhttp(s)アドレスである必要があります。",
   "zh": "sourceGitUrl必须是http(s)地址。"
  },
  "sourceGitUrl 필드는 문자열이어야 합니다.": {
   "en": "The sourceGitUrl field must be a string.",
   "es": "El campo sourceGitUrl debe ser una cadena.",
   "ja": "sourceGitUrlフィールドは文字列である必要があります。",
   "zh": "sourceGitUrl字段必须是字符串。"
  },
  "spec.columns 는 [{name, type?, unit?, description?, required?}] 목록이어야 합니다.": {
   "en": "spec.columns must be a list of [{name, type?, unit?, description?, required?}].",
   "es": "spec.columns debe ser una lista de [{name, type?, unit?, description?, required?}].",
   "ja": "spec.columnsは[{name, type?, unit?, description?, required?}]のリストである必要があります。",
   "zh": "spec.columns必须是[{name, type?, unit?, description?, required?}]列表。"
  },
  "specEntryId 는 표현형 분포 항목이어야 합니다.": {
   "en": "specEntryId must be a phenotype distribution entry.",
   "es": "specEntryId debe ser una entrada de distribución fenotípica.",
   "ja": "specEntryIdは表現型分布の項目である必要があります。",
   "zh": "specEntryId必须是表型分布条目。"
  },
  "split 의 train+val+test 는 1 이어야 합니다.": {
   "en": "train+val+test in split must equal 1.",
   "es": "train+val+test en split debe sumar 1.",
   "ja": "splitのtrain+val+testは1である必要があります。",
   "zh": "split中的train+val+test之和必须为1。"
  },
  "staging 승격에는 이 버전의 성공한 벤치마크 결과가 1건 이상 필요합니다.": {
   "en": "Promotion to staging requires at least 1 successful benchmark result for this version.",
   "es": "La promoción a staging requiere al menos 1 resultado de benchmark exitoso de esta versión.",
   "ja": "stagingへの昇格には、このバージョンの成功したベンチマーク結果が1件以上必要です。",
   "zh": "升级到staging至少需要该版本的1条成功的基准测试结果。"
  },
  "startedAt 은 ISO 8601 이어야 합니다.": {
   "en": "startedAt must be ISO 8601.",
   "es": "startedAt debe tener formato ISO 8601.",
   "ja": "startedAtはISO 8601形式である必要があります。",
   "zh": "startedAt必须是ISO 8601格式。"
  },
  "state 가 올바르지 않습니다.": {
   "en": "state is invalid.",
   "es": "state no es válido.",
   "ja": "stateが正しくありません。",
   "zh": "state无效。"
  },
  "state 는 open 또는 closed 여야 합니다.": {
   "en": "state must be open or closed.",
   "es": "state debe ser open o closed.",
   "ja": "stateはopenまたはclosedである必要があります。",
   "zh": "state必须是open或closed。"
  },
  "status · roleIds · permissionKeys 중 하나 이상이 필요합니다.": {
   "en": "At least one of status, roleIds, or permissionKeys is required.",
   "es": "Se requiere al menos uno de status, roleIds o permissionKeys.",
   "ja": "status・roleIds・permissionKeysのうち1つ以上が必要です。",
   "zh": "status、roleIds、permissionKeys中至少需要一个。"
  },
  "status 는 active(승인·해제) · suspended(정지) 중 하나입니다.": {
   "en": "status must be one of active (approve/release) or suspended (suspend).",
   "es": "status debe ser uno de active (aprobar/liberar) o suspended (suspender).",
   "ja": "statusはactive(承認・解除)またはsuspended(停止)のいずれかです。",
   "zh": "status必须是active(批准·解除)或suspended(停用)之一。"
  },
  "status 는 draft 또는 submitted 입니다.": {
   "en": "status must be draft or submitted.",
   "es": "status debe ser draft o submitted.",
   "ja": "statusはdraftまたはsubmittedです。",
   "zh": "status必须是draft或submitted。"
  },
  "status 는 ok · error · pending 중 하나입니다.": {
   "en": "status must be one of ok, error, or pending.",
   "es": "status debe ser uno de ok, error o pending.",
   "ja": "statusはok・error・pendingのいずれかです。",
   "zh": "status必须是ok、error、pending之一。"
  },
  "status 는 unverified · pending · active · suspended 중 하나입니다.": {
   "en": "status must be one of unverified, pending, active, or suspended.",
   "es": "status debe ser uno de unverified, pending, active o suspended.",
   "ja": "statusはunverified・pending・active・suspendedのいずれかです。",
   "zh": "status必须是unverified、pending、active、suspended之一。"
  },
  "steps 는 배열이어야 합니다.": {
   "en": "steps must be an array.",
   "es": "steps debe ser un arreglo.",
   "ja": "stepsは配列である必要があります。",
   "zh": "steps必须是数组。"
  },
  "steps 는 최소 한 단계 이상이어야 합니다.": {
   "en": "steps must have at least one step.",
   "es": "steps debe tener al menos un paso.",
   "ja": "stepsは最低1つのステップが必要です。",
   "zh": "steps至少需要一个步骤。"
  },
  "steps 의 항목은 객체여야 합니다.": {
   "en": "Each item in steps must be an object.",
   "es": "Los elementos de steps deben ser objetos.",
   "ja": "stepsの項目はオブジェクトである必要があります。",
   "zh": "steps中的项必须是对象。"
  },
  "steps 필드는 배열이어야 합니다.": {
   "en": "The steps field must be an array.",
   "es": "El campo steps debe ser un arreglo.",
   "ja": "stepsフィールドは配列である必要があります。",
   "zh": "steps字段必须是数组。"
  },
  "steps 필드는 필수입니다.": {
   "en": "The steps field is required.",
   "es": "El campo steps es obligatorio.",
   "ja": "stepsフィールドは必須です。",
   "zh": "steps字段为必填项。"
  },
  "steps[].notifyChannels 필드는 배열이어야 합니다.": {
   "en": "The steps[].notifyChannels field must be an array.",
   "es": "El campo steps[].notifyChannels debe ser un arreglo.",
   "ja": "steps[].notifyChannelsフィールドは配列である必要があります。",
   "zh": "steps[].notifyChannels字段必须是数组。"
  },
  "steps[].notifyOnComplete 필드는 불리언이어야 합니다.": {
   "en": "The steps[].notifyOnComplete field must be a boolean.",
   "es": "El campo steps[].notifyOnComplete debe ser un booleano.",
   "ja": "steps[].notifyOnCompleteフィールドは真偽値である必要があります。",
   "zh": "steps[].notifyOnComplete字段必须是布尔值。"
  },
  "storageClassId 에 해당하는 StorageClass 가 없습니다.": {
   "en": "No StorageClass matches storageClassId.",
   "es": "No hay ningún StorageClass que coincida con storageClassId.",
   "ja": "storageClassIdに該当するStorageClassがありません。",
   "zh": "没有与storageClassId对应的StorageClass。"
  },
  "studioSettings 필드는 객체여야 합니다.": {
   "en": "The studioSettings field must be an object.",
   "es": "El campo studioSettings debe ser un objeto.",
   "ja": "studioSettingsフィールドはオブジェクトである必要があります。",
   "zh": "studioSettings字段必须是对象。"
  },
  "studioSettings.serviceReplicas 필드는 정수여야 합니다.": {
   "en": "The studioSettings.serviceReplicas field must be an integer.",
   "es": "El campo studioSettings.serviceReplicas debe ser un entero.",
   "ja": "studioSettings.serviceReplicasフィールドは整数である必要があります。",
   "zh": "studioSettings.serviceReplicas字段必须是整数。"
  },
  "studioSettings.studioMemoryGb 는 정수여야 합니다(정본 컬럼이 INT 입니다).": {
   "en": "studioSettings.studioMemoryGb must be an integer (the canonical column is INT).",
   "es": "studioSettings.studioMemoryGb debe ser un entero (la columna canónica es INT).",
   "ja": "studioSettings.studioMemoryGbは整数である必要があります(正本カラムがINTです)。",
   "zh": "studioSettings.studioMemoryGb必须是整数(正本列为INT)。"
  },
  "subjectIds (합성사용자 id 목록)": {
   "en": "subjectIds (list of synthetic user ids)",
   "es": "subjectIds (lista de ids de usuarios sintéticos)",
   "ja": "subjectIds(合成ユーザー id の一覧)",
   "zh": "subjectIds(合成用户 id 列表)"
  },
  "subjectIds 에 중복": {
   "en": "Duplicates in subjectIds",
   "es": "Duplicados en subjectIds",
   "ja": "subjectIds に重複",
   "zh": "subjectIds 中有重复"
  },
  "system 메시지는 messages 의 맨 앞에만 둘 수 있습니다.": {
   "en": "A system message can only be placed at the very beginning of messages.",
   "es": "El mensaje system solo puede colocarse al principio de messages.",
   "ja": "systemメッセージはmessagesの先頭にのみ置けます。",
   "zh": "system消息只能放在messages的最前面。"
  },
  "tag 는 v숫자 형태(버전 번호와 혼동)를 쓸 수 없습니다.": {
   "en": "tag cannot use a v-number form (to avoid confusion with version numbers).",
   "es": "tag no puede usar la forma v más número (se confunde con los números de versión).",
   "ja": "tagにvと数字の形式(バージョン番号と紛らわしい)は使用できません。",
   "zh": "tag不能使用v加数字的形式(易与版本号混淆)。"
  },
  "tag 는 영문/숫자로 시작하는 1~50자([A-Za-z0-9._-])여야 합니다.": {
   "en": "tag must be 1 to 50 characters starting with a letter or digit ([A-Za-z0-9._-]).",
   "es": "tag debe tener de 1 a 50 caracteres y comenzar con una letra o un dígito ([A-Za-z0-9._-]).",
   "ja": "tagは英字または数字で始まる1~50文字([A-Za-z0-9._-])である必要があります。",
   "zh": "tag必须以字母或数字开头,长度为1~50个字符([A-Za-z0-9._-])。"
  },
  "tags 는 문자열 목록이어야 합니다.": {
   "en": "tags must be a list of strings.",
   "es": "tags debe ser una lista de cadenas.",
   "ja": "tagsは文字列のリストである必要があります。",
   "zh": "tags必须是字符串列表。"
  },
  "tags 항목은 문자열이어야 합니다.": {
   "en": "Items in tags must be strings.",
   "es": "Los elementos de tags deben ser cadenas.",
   "ja": "tagsの項目は文字列である必要があります。",
   "zh": "tags中的项必须是字符串。"
  },
  "targetType 은 agent · serving 중 하나입니다.": {
   "en": "targetType must be one of agent or serving.",
   "es": "targetType debe ser uno de agent o serving.",
   "ja": "targetTypeはagentまたはservingのいずれかです。",
   "zh": "targetType必须是agent或serving之一。"
  },
  "targetType(agent·serving)과 targetId 가 필요합니다.": {
   "en": "targetType (agent or serving) and targetId are required.",
   "es": "Se requieren targetType (agent o serving) y targetId.",
   "ja": "targetType(agentまたはserving)とtargetIdが必要です。",
   "zh": "需要targetType(agent或serving)和targetId。"
  },
  "targets 는 문자열 배열이어야 합니다.": {
   "en": "targets must be an array of strings.",
   "es": "targets debe ser un arreglo de cadenas.",
   "ja": "targets は文字列の配列である必要があります。",
   "zh": "targets 必须是字符串数组。"
  },
  "targets 는 하나 이상이어야 합니다.": {
   "en": "targets must contain at least one item.",
   "es": "targets debe contener al menos un elemento.",
   "ja": "targetsは1つ以上必要です。",
   "zh": "targets至少需要一项。"
  },
  "targets 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in targets must be an object.",
   "es": "Cada elemento de targets debe ser un objeto.",
   "ja": "targetsの各項目はオブジェクトである必要があります。",
   "zh": "targets中的每一项都必须是对象。"
  },
  "targets 필드는 배열이어야 합니다.": {
   "en": "The targets field must be an array.",
   "es": "El campo targets debe ser un arreglo.",
   "ja": "targetsフィールドは配列である必要があります。",
   "zh": "targets字段必须是数组。"
  },
  "targets[].id 필드는 문자열이어야 합니다.": {
   "en": "The targets[].id field must be a string.",
   "es": "El campo targets[].id debe ser una cadena.",
   "ja": "targets[].idフィールドは文字列である必要があります。",
   "zh": "targets[].id字段必须是字符串。"
  },
  "targets[].role 필드는 문자열이어야 합니다.": {
   "en": "The targets[].role field must be a string.",
   "es": "El campo targets[].role debe ser una cadena.",
   "ja": "targets[].roleフィールドは文字列である必要があります。",
   "zh": "targets[].role字段必须是字符串。"
  },
  "task 쿼리 파라미터는 필수입니다.": {
   "en": "The task query parameter is required.",
   "es": "El parámetro de consulta task es obligatorio.",
   "ja": "taskクエリパラメータは必須です。",
   "zh": "task查询参数为必填项。"
  },
  "taskDatasets 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in taskDatasets must be an object.",
   "es": "Cada elemento de taskDatasets debe ser un objeto.",
   "ja": "taskDatasetsの各項目はオブジェクトである必要があります。",
   "zh": "taskDatasets中的每一项都必须是对象。"
  },
  "taskDatasets 필드는 객체여야 합니다.": {
   "en": "The taskDatasets field must be an object.",
   "es": "El campo taskDatasets debe ser un objeto.",
   "ja": "taskDatasetsフィールドはオブジェクトである必要があります。",
   "zh": "taskDatasets字段必须是对象。"
  },
  "taskDatasets 필드는 배열이어야 합니다.": {
   "en": "The taskDatasets field must be an array.",
   "es": "El campo taskDatasets debe ser un arreglo.",
   "ja": "taskDatasetsフィールドは配列である必要があります。",
   "zh": "taskDatasets字段必须是数组。"
  },
  "taskNames 필드는 배열이어야 합니다.": {
   "en": "The taskNames field must be an array.",
   "es": "El campo taskNames debe ser un arreglo.",
   "ja": "taskNamesフィールドは配列である必要があります。",
   "zh": "taskNames字段必须是数组。"
  },
  "tasks 는 1개 이상이어야 합니다.": {
   "en": "tasks must have at least 1 item.",
   "es": "tasks debe tener al menos 1 elemento.",
   "ja": "tasksは1つ以上必要です。",
   "zh": "tasks至少需要1项。"
  },
  "tasks 의 scriptCommitId 는 문자열이어야 합니다.": {
   "en": "scriptCommitId in tasks must be a string.",
   "es": "scriptCommitId en tasks debe ser una cadena.",
   "ja": "tasksのscriptCommitIdは文字列である必要があります。",
   "zh": "tasks中的scriptCommitId必须是字符串。"
  },
  "tasks 의 scriptId 는 문자열이어야 합니다.": {
   "en": "scriptId in tasks must be a string.",
   "es": "scriptId en tasks debe ser una cadena.",
   "ja": "tasksのscriptIdは文字列である必要があります。",
   "zh": "tasks中的scriptId必须是字符串。"
  },
  "tasks 필드는 배열이어야 합니다.": {
   "en": "The tasks field must be an array.",
   "es": "El campo tasks debe ser un arreglo.",
   "ja": "tasksフィールドは配列である必要があります。",
   "zh": "tasks字段必须是数组。"
  },
  "tasks 필드는 필수입니다.": {
   "en": "The tasks field is required.",
   "es": "El campo tasks es obligatorio.",
   "ja": "tasksフィールドは必須です。",
   "zh": "tasks字段为必填项。"
  },
  "text 가 필요합니다.": {
   "en": "text is required.",
   "es": "text es obligatorio.",
   "ja": "textは必須です。",
   "zh": "text为必填项。"
  },
  "text 는 문자열이어야 합니다.": {
   "en": "text must be a string.",
   "es": "text debe ser una cadena.",
   "ja": "textは文字列である必要があります。",
   "zh": "text必须是字符串。"
  },
  "text 필드는 문자열이어야 합니다.": {
   "en": "The text field must be a string.",
   "es": "El campo text debe ser una cadena.",
   "ja": "textフィールドは文字列である必要があります。",
   "zh": "text字段必须是字符串。"
  },
  "text 필드는 비어 있을 수 없습니다.": {
   "en": "The text field cannot be empty.",
   "es": "El campo text no puede estar vacío.",
   "ja": "textフィールドは空にできません。",
   "zh": "text字段不能为空。"
  },
  "text 필드는 필수입니다.": {
   "en": "The text field is required.",
   "es": "El campo text es obligatorio.",
   "ja": "textフィールドは必須です。",
   "zh": "text字段为必填项。"
  },
  "texts 는 비어 있지 않은 문자열 배열이어야 합니다.": {
   "en": "texts must be a non-empty array of strings.",
   "es": "texts debe ser un arreglo no vacío de cadenas.",
   "ja": "textsは空でない文字列の配列である必要があります。",
   "zh": "texts必须是非空字符串数组。"
  },
  "texts 는 비어 있지 않은 배열이어야 합니다.": {
   "en": "texts must be a non-empty array.",
   "es": "texts debe ser un arreglo no vacío.",
   "ja": "textsは空でない配列である必要があります。",
   "zh": "texts必须是非空数组。"
  },
  "texts 의 각 항목은 빈 문자열이 아닌 문자열이어야 합니다.": {
   "en": "Each item in texts must be a non-empty string.",
   "es": "Cada elemento de texts debe ser una cadena no vacía.",
   "ja": "textsの各項目は空でない文字列である必要があります。",
   "zh": "texts中的每一项都必须是非空字符串。"
  },
  "threadId 가 올바르지 않습니다.": {
   "en": "threadId is invalid.",
   "es": "threadId no es válido.",
   "ja": "threadIdが正しくありません。",
   "zh": "threadId无效。"
  },
  "threadId 가 필요합니다.": {
   "en": "threadId is required.",
   "es": "threadId es obligatorio.",
   "ja": "threadIdは必須です。",
   "zh": "threadId为必填项。"
  },
  "threshold 가 필요합니다.": {
   "en": "threshold is required.",
   "es": "threshold es obligatorio.",
   "ja": "thresholdは必須です。",
   "zh": "threshold为必填项。"
  },
  "threshold 는 0 이상이어야 합니다.": {
   "en": "threshold must be 0 or greater.",
   "es": "threshold debe ser 0 o mayor.",
   "ja": "thresholdは0以上である必要があります。",
   "zh": "threshold必须大于等于0。"
  },
  "threshold 는 숫자여야 합니다.": {
   "en": "threshold must be a number.",
   "es": "threshold debe ser un número.",
   "ja": "thresholdは数値である必要があります。",
   "zh": "threshold必须是数字。"
  },
  "threshold 는 숫자입니다.": {
   "en": "threshold must be a number.",
   "es": "threshold debe ser un número.",
   "ja": "thresholdは数値である必要があります。",
   "zh": "threshold必须是数字。"
  },
  "thresholds 는 watch < caution < danger 여야 합니다.": {
   "en": "thresholds must satisfy watch < caution < danger.",
   "es": "thresholds debe cumplir watch < caution < danger.",
   "ja": "thresholdsはwatch < caution < dangerである必要があります。",
   "zh": "thresholds必须满足watch < caution < danger。"
  },
  "thresholds 는 {watch, caution, danger} 객체여야 합니다.": {
   "en": "thresholds must be a {watch, caution, danger} object.",
   "es": "thresholds debe ser un objeto {watch, caution, danger}.",
   "ja": "thresholdsは{watch, caution, danger}オブジェクトである必要があります。",
   "zh": "thresholds必须是{watch, caution, danger}对象。"
  },
  "title/base/head 는 필수입니다.": {
   "en": "title/base/head are required.",
   "es": "title/base/head son obligatorios.",
   "ja": "title/base/headは必須です。",
   "zh": "title/base/head为必填项。"
  },
  "tool-service 에 연결할 수 없습니다.": {
   "en": "Unable to connect to tool-service.",
   "es": "No se puede conectar con tool-service.",
   "ja": "tool-serviceに接続できません。",
   "zh": "无法连接到tool-service。"
  },
  "toolMode 는 native 또는 json 입니다.": {
   "en": "toolMode must be native or json.",
   "es": "toolMode debe ser native o json.",
   "ja": "toolModeはnativeまたはjsonです。",
   "zh": "toolMode必须是native或json。"
  },
  "toolName 이 필요합니다.": {
   "en": "toolName is required.",
   "es": "toolName es obligatorio.",
   "ja": "toolNameは必須です。",
   "zh": "toolName为必填项。"
  },
  "tools 는 배열이어야 합니다.": {
   "en": "tools must be an array.",
   "es": "tools debe ser un arreglo.",
   "ja": "toolsは配列である必要があります。",
   "zh": "tools必须是数组。"
  },
  "tools 의 각 항목에는 name 이 필요합니다.": {
   "en": "Each item in tools requires a name.",
   "es": "Cada elemento de tools requiere un name.",
   "ja": "toolsの各項目にはnameが必要です。",
   "zh": "tools的每一项都需要name。"
  },
  "tools[].inputSchema 는 객체여야 합니다.": {
   "en": "tools[].inputSchema must be an object.",
   "es": "tools[].inputSchema debe ser un objeto.",
   "ja": "tools[].inputSchemaはオブジェクトである必要があります。",
   "zh": "tools[].inputSchema必须是对象。"
  },
  "training-service 응답에 잡 id 가 없습니다.": {
   "en": "The training-service response has no job id.",
   "es": "La respuesta de training-service no incluye un id de trabajo.",
   "ja": "training-serviceの応答にジョブIDがありません。",
   "zh": "training-service的响应中没有作业id。"
  },
  "transformSql 은 20000자 이하여야 합니다.": {
   "en": "transformSql must be 20000 characters or fewer.",
   "es": "transformSql debe tener 20000 caracteres o menos.",
   "ja": "transformSqlは20000文字以下である必要があります。",
   "zh": "transformSql不能超过20000个字符。"
  },
  "transformSql 은 문자열이어야 합니다.": {
   "en": "transformSql must be a string.",
   "es": "transformSql debe ser una cadena.",
   "ja": "transformSqlは文字列である必要があります。",
   "zh": "transformSql必须是字符串。"
  },
  "tryNumber 는 1 이상의 정수여야 합니다.": {
   "en": "tryNumber must be an integer of 1 or greater.",
   "es": "tryNumber debe ser un entero mayor o igual que 1.",
   "ja": "tryNumberは1以上の整数である必要があります。",
   "zh": "tryNumber必须是大于等于1的整数。"
  },
  "type 이 json 인 설정의 value 는 유효한 JSON 문서여야 합니다.": {
   "en": "For settings whose type is json, value must be a valid JSON document.",
   "es": "En los ajustes cuyo type es json, value debe ser un documento JSON válido.",
   "ja": "typeがjsonの設定のvalueは有効なJSONドキュメントである必要があります。",
   "zh": "type为json的设置,其value必须是有效的JSON文档。"
  },
  "type 필드는 필수입니다.": {
   "en": "The type field is required.",
   "es": "El campo type es obligatorio.",
   "ja": "typeフィールドは必須です。",
   "zh": "type字段为必填项。"
  },
  "tzOffset 은 -840~840 분입니다.": {
   "en": "tzOffset must be between -840 and 840 minutes.",
   "es": "tzOffset debe estar entre -840 y 840 minutos.",
   "ja": "tzOffsetは-840~840分です。",
   "zh": "tzOffset必须在-840~840分钟之间。"
  },
  "userContent 가 필요합니다.": {
   "en": "userContent is required.",
   "es": "userContent es obligatorio.",
   "ja": "userContentは必須です。",
   "zh": "userContent为必填项。"
  },
  "userId 가 올바르지 않습니다.": {
   "en": "userId is invalid.",
   "es": "userId no es válido.",
   "ja": "userIdが正しくありません。",
   "zh": "userId无效。"
  },
  "userId 가 필요합니다.": {
   "en": "userId is required.",
   "es": "userId es obligatorio.",
   "ja": "userIdは必須です。",
   "zh": "userId为必填项。"
  },
  "userId 쿼리 파라미터가 필요합니다.": {
   "en": "The userId query parameter is required.",
   "es": "Se requiere el parámetro de consulta userId.",
   "ja": "userIdクエリパラメータが必要です。",
   "zh": "需要userId查询参数。"
  },
  "userText 가 필요합니다.": {
   "en": "userText is required.",
   "es": "userText es obligatorio.",
   "ja": "userTextは必須です。",
   "zh": "userText为必填项。"
  },
  "value 필드는 문자열이어야 합니다.": {
   "en": "The value field must be a string.",
   "es": "El campo value debe ser una cadena.",
   "ja": "valueフィールドは文字列である必要があります。",
   "zh": "value字段必须是字符串。"
  },
  "values 는 {문자열 키: 문자열 값} 이어야 합니다.": {
   "en": "values must be {string key: string value}.",
   "es": "values debe ser {clave de cadena: valor de cadena}.",
   "ja": "valuesは{文字列キー: 文字列値}である必要があります。",
   "zh": "values必须是{字符串键: 字符串值}。"
  },
  "values 는 비어 있지 않은 객체여야 합니다.": {
   "en": "values must be a non-empty object.",
   "es": "values debe ser un objeto no vacío.",
   "ja": "valuesは空でないオブジェクトである必要があります。",
   "zh": "values必须是非空对象。"
  },
  "version (버전 id · v<n> · 태그) 가 필요합니다.": {
   "en": "version (version id, v<n>, or tag) is required.",
   "es": "Se requiere version (id de versión, v<n> o etiqueta).",
   "ja": "version(バージョンID・v<n>・タグ)が必要です。",
   "zh": "需要version(版本id、v<n>或标签)。"
  },
  "version 은 문자열이어야 합니다.": {
   "en": "version must be a string.",
   "es": "version debe ser una cadena.",
   "ja": "versionは文字列である必要があります。",
   "zh": "version必须是字符串。"
  },
  "version 이 필요합니다.": {
   "en": "version is required.",
   "es": "version es obligatorio.",
   "ja": "versionは必須です。",
   "zh": "version为必填项。"
  },
  "version 쿼리가 필요합니다.": {
   "en": "The version query is required.",
   "es": "Se requiere la consulta version.",
   "ja": "versionクエリが必要です。",
   "zh": "需要version查询参数。"
  },
  "version/file/sig 가 필요합니다.": {
   "en": "version/file/sig are required.",
   "es": "Se requieren version/file/sig.",
   "ja": "version/file/sigが必要です。",
   "zh": "需要version/file/sig。"
  },
  "versions 안에 같은 id 가 두 번 있습니다.": {
   "en": "The same id appears twice in versions.",
   "es": "El mismo id aparece dos veces en versions.",
   "ja": "versions内に同じidが2回あります。",
   "zh": "versions中同一个id出现了两次。"
  },
  "versions 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in versions must be an object.",
   "es": "Cada elemento de versions debe ser un objeto.",
   "ja": "versionsの各項目はオブジェクトである必要があります。",
   "zh": "versions中的每一项都必须是对象。"
  },
  "versions 필드는 배열이어야 합니다.": {
   "en": "The versions field must be an array.",
   "es": "El campo versions debe ser un arreglo.",
   "ja": "versionsフィールドは配列である必要があります。",
   "zh": "versions字段必须是数组。"
  },
  "viewAll 은 true/false 입니다.": {
   "en": "viewAll must be true or false.",
   "es": "viewAll debe ser true o false.",
   "ja": "viewAllはtrueまたはfalseです。",
   "zh": "viewAll必须是true或false。"
  },
  "volumeAttachments 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in volumeAttachments must be an object.",
   "es": "Cada elemento de volumeAttachments debe ser un objeto.",
   "ja": "volumeAttachmentsの各項目はオブジェクトである必要があります。",
   "zh": "volumeAttachments中的每一项都必须是对象。"
  },
  "volumeAttachments 필드는 배열이어야 합니다.": {
   "en": "The volumeAttachments field must be an array.",
   "es": "El campo volumeAttachments debe ser un arreglo.",
   "ja": "volumeAttachmentsフィールドは配列である必要があります。",
   "zh": "volumeAttachments字段必须是数组。"
  },
  "volumeId 가 필요합니다.": {
   "en": "volumeId is required.",
   "es": "volumeId es obligatorio.",
   "ja": "volumeIdは必須です。",
   "zh": "volumeId为必填项。"
  },
  "volumeId 에 해당하는 볼륨이 없습니다.": {
   "en": "No volume matches volumeId.",
   "es": "No hay ningún volumen que coincida con volumeId.",
   "ja": "volumeIdに該当するボリュームがありません。",
   "zh": "没有与volumeId对应的卷。"
  },
  "volumeIds 의 각 항목은 비어 있지 않은 문자열이어야 합니다.": {
   "en": "Each item in volumeIds must be a non-empty string.",
   "es": "Cada elemento de volumeIds debe ser una cadena no vacía.",
   "ja": "volumeIdsの各項目は空でない文字列である必要があります。",
   "zh": "volumeIds中的每一项都必须是非空字符串。"
  },
  "volumeIds 필드는 문자열 배열이어야 합니다.": {
   "en": "The volumeIds field must be an array of strings.",
   "es": "El campo volumeIds debe ser un arreglo de cadenas.",
   "ja": "volumeIdsフィールドは文字列の配列である必要があります。",
   "zh": "volumeIds字段必须是字符串数组。"
  },
  "volumes 는 배열이어야 합니다.": {
   "en": "volumes must be an array.",
   "es": "volumes debe ser un arreglo.",
   "ja": "volumesは配列である必要があります。",
   "zh": "volumes必须是数组。"
  },
  "volumes 의 각 항목은 객체여야 합니다.": {
   "en": "Each item in volumes must be an object.",
   "es": "Cada elemento de volumes debe ser un objeto.",
   "ja": "volumesの各項目はオブジェクトである必要があります。",
   "zh": "volumes中的每一项都必须是对象。"
  },
  "vulnerabilityIds 는 비어 있지 않은 문자열 배열이어야 합니다.": {
   "en": "vulnerabilityIds must be a non-empty array of strings.",
   "es": "vulnerabilityIds debe ser un arreglo no vacío de cadenas.",
   "ja": "vulnerabilityIdsは空でない文字列の配列である必要があります。",
   "zh": "vulnerabilityIds必须是非空字符串数组。"
  },
  "webAuthMode 는 anonymous/oncloud/custom/members 중 하나여야 합니다.": {
   "en": "webAuthMode must be one of anonymous/oncloud/custom/members.",
   "es": "webAuthMode debe ser uno de anonymous/oncloud/custom/members.",
   "ja": "webAuthModeはanonymous/oncloud/custom/membersのいずれかである必要があります。",
   "zh": "webAuthMode必须是anonymous/oncloud/custom/members之一。"
  },
  "webCustomAuthUrl 은 http(s) URL 이어야 합니다.": {
   "en": "webCustomAuthUrl must be an http(s) URL.",
   "es": "webCustomAuthUrl debe ser una URL http(s).",
   "ja": "webCustomAuthUrlはhttp(s) URLである必要があります。",
   "zh": "webCustomAuthUrl必须是http(s) URL。"
  },
  "webEnabled 는 boolean 이어야 합니다.": {
   "en": "webEnabled must be a boolean.",
   "es": "webEnabled debe ser un booleano.",
   "ja": "webEnabledは真偽値である必要があります。",
   "zh": "webEnabled必须是布尔值。"
  },
  "webMemberStore 는 local/keycloak 중 하나여야 합니다.": {
   "en": "webMemberStore must be one of local/keycloak.",
   "es": "webMemberStore debe ser uno de local/keycloak.",
   "ja": "webMemberStoreはlocal/keycloakのいずれかである必要があります。",
   "zh": "webMemberStore必须是local/keycloak之一。"
  },
  "webSignupPolicy 는 open/approval/invite 중 하나여야 합니다.": {
   "en": "webSignupPolicy must be one of open/approval/invite.",
   "es": "webSignupPolicy debe ser uno de open/approval/invite.",
   "ja": "webSignupPolicyはopen/approval/inviteのいずれかである必要があります。",
   "zh": "webSignupPolicy必须是open/approval/invite之一。"
  },
  "webSocialProviders 는 google/naver/kakao 배열이어야 합니다.": {
   "en": "webSocialProviders must be an array of google/naver/kakao.",
   "es": "webSocialProviders debe ser un arreglo de google/naver/kakao.",
   "ja": "webSocialProvidersはgoogle/naver/kakaoの配列である必要があります。",
   "zh": "webSocialProviders必须是google/naver/kakao数组。"
  },
  "webhook 서명이 올바르지 않습니다.": {
   "en": "The webhook signature is invalid.",
   "es": "La firma del webhook no es válida.",
   "ja": "webhookの署名が正しくありません。",
   "zh": "webhook签名无效。"
  },
  "weight/shadowRate 는 0~100 정수여야 합니다.": {
   "en": "weight/shadowRate must be integers between 0 and 100.",
   "es": "weight/shadowRate deben ser enteros entre 0 y 100.",
   "ja": "weight/shadowRateは0~100の整数である必要があります。",
   "zh": "weight/shadowRate必须是0~100之间的整数。"
  },
  "weightB 는 0~100 정수여야 합니다.": {
   "en": "weightB must be an integer between 0 and 100.",
   "es": "weightB debe ser un entero entre 0 y 100.",
   "ja": "weightBは0~100の整数である必要があります。",
   "zh": "weightB必须是0~100之间的整数。"
  },
  "whenValues · whenPath 는 whenColumn 과 함께 써야 합니다.": {
   "en": "whenValues and whenPath must be used together with whenColumn.",
   "es": "whenValues y whenPath deben usarse junto con whenColumn.",
   "ja": "whenValues・whenPath は whenColumn と一緒に指定する必要があります。",
   "zh": "whenValues · whenPath 必须与 whenColumn 一起使用。"
  },
  "winner 는 A 또는 B 여야 합니다.": {
   "en": "winner must be A or B.",
   "es": "winner debe ser A o B.",
   "ja": "winnerはAまたはBである必要があります。",
   "zh": "winner必须是A或B。"
  },
  "workflowInputs 는 객체여야 합니다.": {
   "en": "workflowInputs must be an object.",
   "es": "workflowInputs debe ser un objeto.",
   "ja": "workflowInputsはオブジェクトである必要があります。",
   "zh": "workflowInputs必须是对象。"
  },
  "workflowInputs 의 각 액션 값은 배열이어야 합니다.": {
   "en": "Each action value in workflowInputs must be an array.",
   "es": "El valor de cada acción en workflowInputs debe ser un arreglo.",
   "ja": "workflowInputsの各アクションの値は配列である必要があります。",
   "zh": "workflowInputs中每个动作的值都必须是数组。"
  },
  "workflowInputs 항목은 {key, value} 객체여야 합니다.": {
   "en": "Each workflowInputs item must be a {key, value} object.",
   "es": "Cada elemento de workflowInputs debe ser un objeto {key, value}.",
   "ja": "workflowInputsの各項目は{key, value}オブジェクトである必要があります。",
   "zh": "workflowInputs的每一项都必须是{key, value}对象。"
  },
  "workspace 는 {owner, repo, baseBranch} 객체여야 합니다.": {
   "en": "workspace must be an {owner, repo, baseBranch} object.",
   "es": "workspace debe ser un objeto {owner, repo, baseBranch}.",
   "ja": "workspaceは{owner, repo, baseBranch}オブジェクトである必要があります。",
   "zh": "workspace必须是{owner, repo, baseBranch}对象。"
  },
  "workspace 에는 developmentProjectId 가 필요합니다.": {
   "en": "workspace requires developmentProjectId.",
   "es": "workspace requiere developmentProjectId.",
   "ja": "workspaceにはdevelopmentProjectIdが必要です。",
   "zh": "workspace需要developmentProjectId。"
  },
  "workspace 의 owner · repo · baseBranch 가 올바르지 않습니다.": {
   "en": "owner, repo, or baseBranch in workspace is invalid.",
   "es": "owner, repo o baseBranch en workspace no son válidos.",
   "ja": "workspaceのowner・repo・baseBranchが正しくありません。",
   "zh": "workspace中的owner、repo、baseBranch无效。"
  },
  "가드레일 차단(출력)": {
   "en": "Guardrail blocked (output)",
   "es": "Bloqueado por guardrail (salida)",
   "ja": "ガードレールによりブロックされました(出力)",
   "zh": "护栏已拦截(输出)"
  },
  "가입 승인 대기 중인 사용자로는 접속할 수 없습니다.": {
   "en": "Users pending signup approval cannot sign in.",
   "es": "Los usuarios con el registro pendiente de aprobación no pueden conectarse.",
   "ja": "サインアップ承認待ちのユーザーは接続できません。",
   "zh": "等待注册审批的用户无法登录。"
  },
  "가입 승인 대기 중인 사용자의 키는 사용할 수 없습니다.": {
   "en": "Keys of users pending signup approval cannot be used.",
   "es": "Las claves de usuarios con el registro pendiente de aprobación no se pueden usar.",
   "ja": "サインアップ承認待ちのユーザーのキーは使用できません。",
   "zh": "等待注册审批的用户的密钥不可用。"
  },
  "가입 승인 대기 중입니다. 관리자가 회원 가입 결재를 승인한 뒤 로그인할 수 있습니다.": {
   "en": "Your signup is pending approval. You can sign in after an administrator approves the signup request.",
   "es": "Su registro está pendiente de aprobación. Podrá iniciar sesión cuando un administrador apruebe la solicitud de registro.",
   "ja": "サインアップ承認待ちです。管理者が会員登録の申請を承認した後でログインできます。",
   "zh": "您的注册正在等待审批。管理员批准会员注册申请后即可登录。"
  },
  "가입 정보가 올바르지 않습니다.": {
   "en": "The signup information is invalid.",
   "es": "La información de registro no es válida.",
   "ja": "登録情報が正しくありません。",
   "zh": "注册信息无效。"
  },
  "가입 확인 메일의 링크를 먼저 열어 주세요.": {
   "en": "Please open the link in the signup confirmation email first.",
   "es": "Primero abra el enlace del correo de confirmación de registro.",
   "ja": "先にサインアップ確認メールのリンクを開いてください。",
   "zh": "请先打开注册确认邮件中的链接。"
  },
  "각 항목에 requestId 또는 invocationId 가 필요합니다.": {
   "en": "Each item requires requestId or invocationId.",
   "es": "Cada elemento requiere requestId o invocationId.",
   "ja": "各項目にrequestIdまたはinvocationIdが必要です。",
   "zh": "每一项都需要requestId或invocationId。"
  },
  "같은 alias 의 Identity Provider 가 이미 있습니다.": {
   "en": "An Identity Provider with the same alias already exists.",
   "es": "Ya existe un Identity Provider con el mismo alias.",
   "ja": "同じaliasのIdentity Providerがすでにあります。",
   "zh": "已存在相同alias的Identity Provider。"
  },
  "같은 sourceRef 의 배포가 이미 있습니다.": {
   "en": "A deployment with the same sourceRef already exists.",
   "es": "Ya existe un despliegue con el mismo sourceRef.",
   "ja": "同じsourceRefのデプロイがすでにあります。",
   "zh": "已存在相同sourceRef的部署。"
  },
  "같은 모델 안에서 버전 문자열이 중복됩니다.": {
   "en": "Version strings are duplicated within the same model.",
   "es": "Hay cadenas de versión duplicadas dentro del mismo modelo.",
   "ja": "同じモデル内でバージョン文字列が重複しています。",
   "zh": "同一模型内的版本字符串重复。"
  },
  "같은 모델을 두 번 등록할 수 없습니다.": {
   "en": "The same model cannot be registered twice.",
   "es": "No se puede registrar el mismo modelo dos veces.",
   "ja": "同じモデルを2回登録することはできません。",
   "zh": "同一个模型不能注册两次。"
  },
  "같은 볼륨을 두 번 붙일 수 없습니다.": {
   "en": "The same volume cannot be attached twice.",
   "es": "No se puede adjuntar el mismo volumen dos veces.",
   "ja": "同じボリュームを2回アタッチすることはできません。",
   "zh": "同一个卷不能挂载两次。"
  },
  "같은 세트·대상의 실행이 이미 진행 중입니다.": {
   "en": "A run for the same set and target is already in progress.",
   "es": "Ya hay una ejecución en curso para el mismo conjunto y destino.",
   "ja": "同じセット・対象の実行がすでに進行中です。",
   "zh": "相同集合和目标的运行已在进行中。"
  },
  "같은 이름·태그의 저장이 이미 진행 중입니다.": {
   "en": "A save with the same name and tag is already in progress.",
   "es": "Ya hay un guardado en curso con el mismo nombre y etiqueta.",
   "ja": "同じ名前・タグの保存がすでに進行中です。",
   "zh": "相同名称和标签的保存已在进行中。"
  },
  "같은 이름의 엔티티가 이미 있습니다.": {
   "en": "An entity with the same name already exists.",
   "es": "Ya existe una entidad con el mismo nombre.",
   "ja": "同じ名前のエンティティがすでにあります。",
   "zh": "已存在同名的实体。"
  },
  "같은 이름의 워크플로우가 이미 있습니다.": {
   "en": "A workflow with the same name already exists.",
   "es": "Ya existe un flujo de trabajo con el mismo nombre.",
   "ja": "同じ名前のワークフローがすでにあります。",
   "zh": "已存在同名的工作流。"
  },
  "같은 이름의 피처 뷰가 이미 있습니다.": {
   "en": "A feature view with the same name already exists.",
   "es": "Ya existe una vista de características con el mismo nombre.",
   "ja": "同じ名前のフィーチャービューがすでにあります。",
   "zh": "已存在同名的特征视图。"
  },
  "같은 이름의 피처 서비스가 이미 있습니다.": {
   "en": "A feature service with the same name already exists.",
   "es": "Ya existe un servicio de características con el mismo nombre.",
   "ja": "同じ名前のフィーチャーサービスがすでにあります。",
   "zh": "已存在同名的特征服务。"
  },
  "같은 자리에 같은 이름의 그룹이 있습니다.": {
   "en": "A group with the same name already exists in the same position.",
   "es": "Ya existe un grupo con el mismo nombre en la misma posición.",
   "ja": "同じ位置に同じ名前のグループがあります。",
   "zh": "同一位置已存在同名的分组。"
  },
  "같은 저장소 브랜치에서 다른 실행이 돌고 있습니다.": {
   "en": "Another run is in progress on the same repository branch.",
   "es": "Hay otra ejecución en curso en la misma rama del repositorio.",
   "ja": "同じリポジトリのブランチで別の実行が進行中です。",
   "zh": "同一仓库分支上有另一个运行正在进行。"
  },
  "개발 템플릿을 등록·수정·삭제하고 템플릿 소스 저장소를 동기화하거나 파일·브랜치를 추가·삭제할 수 있다.": {
   "en": "You can register, edit, and delete development templates, sync template source repositories, and add or delete files and branches.",
   "es": "Puede registrar, editar y eliminar plantillas de desarrollo, sincronizar los repositorios de origen de plantillas y agregar o eliminar archivos y ramas.",
   "ja": "開発テンプレートの登録・編集・削除、テンプレートソースリポジトリの同期、ファイル・ブランチの追加・削除ができます。",
   "zh": "可以注册、修改、删除开发模板,同步模板源仓库,以及添加、删除文件和分支。"
  },
  "개발환경 응답을 해석할 수 없습니다.": {
   "en": "Unable to interpret the development environment response.",
   "es": "No se puede interpretar la respuesta del entorno de desarrollo.",
   "ja": "開発環境の応答を解釈できません。",
   "zh": "无法解析开发环境的响应。"
  },
  "개발환경을 찾을 수 없습니다.": {
   "en": "Development environment not found.",
   "es": "No se encontró el entorno de desarrollo.",
   "ja": "開発環境が見つかりません。",
   "zh": "未找到开发环境。"
  },
  "개인정보·연구 이용 동의 확인": {
   "en": "Confirm consent to personal data and research use",
   "es": "Confirmar el consentimiento de datos personales y uso en investigación",
   "ja": "個人情報・研究利用への同意確認",
   "zh": "确认个人信息及研究使用同意"
  },
  "개인정보가 있어 내부에 남김": {
   "en": "Kept internal because it contains personal data",
   "es": "Se mantiene interno porque contiene datos personales",
   "ja": "個人情報があるため内部に保持",
   "zh": "含有个人信息，保留在内部"
  },
  "갱신 토큰이 올바르지 않습니다.": {
   "en": "The refresh token is invalid.",
   "es": "El token de actualización no es válido.",
   "ja": "リフレッシュトークンが正しくありません。",
   "zh": "刷新令牌无效。"
  },
  "검수 전 앱은 개발자센터에 등록한 멤버만 로그인됩니다. 전사 공개는 검수를 신청하세요.": {
   "en": "Before review, only members registered in the Developer Center can log in to the app. To open it company-wide, apply for review.",
   "es": "Antes de la revisión, solo los miembros registrados en el Centro de Desarrolladores pueden iniciar sesión en la app. Para abrirla a toda la empresa, solicite la revisión.",
   "ja": "審査前のアプリは、デベロッパーセンターに登録したメンバーのみログインできます。全社公開するには審査を申請してください。",
   "zh": "审核前的应用只有在开发者中心注册的成员才能登录。如需全公司开放，请申请审核。"
  },
  "검토 큐의 후보를 채택·수정·병합·기각하고 개념·계층·관계·공리를 고칠 수 있다.": {
   "en": "Can accept, edit, merge and reject candidates in the review queue and edit concepts, hierarchies, relations and axioms.",
   "es": "Puede aceptar, editar, fusionar y rechazar candidatos de la cola de revisión y editar conceptos, jerarquías, relaciones y axiomas.",
   "ja": "レビューキューの候補を採用・修正・統合・却下し、概念・階層・関係・公理を編集できる。",
   "zh": "可以采纳、修改、合并、驳回审核队列中的候选项,并修改概念、层级、关系和公理。"
  },
  "게시 게이트를 확인하고 온톨로지 버전을 게시할 수 있다.": {
   "en": "Can check the publish gate and publish ontology versions.",
   "es": "Puede comprobar la puerta de publicación y publicar versiones de la ontología.",
   "ja": "公開ゲートを確認し、オントロジーバージョンを公開できる。",
   "zh": "可以检查发布门禁并发布本体版本。"
  },
  "게시 실패": {
   "en": "Publish failed",
   "es": "Error al publicar",
   "ja": "公開に失敗しました",
   "zh": "发布失败"
  },
  "게시 폴더는 한글·영문·숫자·._- 로 된 상대 경로여야 합니다(최대 6단계).": {
   "en": "The publish folder must be a relative path made of Hangul, letters, digits, and ._- (up to 6 levels).",
   "es": "La carpeta de publicación debe ser una ruta relativa formada por caracteres hangul, letras, dígitos y ._- (hasta 6 niveles).",
   "ja": "公開フォルダは、ハングル・英字・数字・._-で構成された相対パス(最大6階層)である必要があります。",
   "zh": "发布文件夹必须是由韩文字符、字母、数字和._-组成的相对路径(最多6级)。"
  },
  "게시할 산출물이 없습니다(배치 폴더가 비었습니다).": {
   "en": "There are no artifacts to publish (the batch folder is empty).",
   "es": "No hay artefactos para publicar (la carpeta del lote está vacía).",
   "ja": "公開する成果物がありません(バッチフォルダが空です)。",
   "zh": "没有可发布的产物(批处理文件夹为空)。"
  },
  "게이트웨이에는 진동을 주입할 수 없습니다.": {
   "en": "Vibration cannot be injected into a gateway.",
   "es": "No se puede inyectar vibración en una puerta de enlace.",
   "ja": "ゲートウェイには振動を注入できません。",
   "zh": "无法向网关注入振动。"
  },
  "결재 대기 중인 승격 요청이 있는 버전은 삭제할 수 없습니다.": {
   "en": "A version with a pending promotion approval request cannot be deleted.",
   "es": "No se puede eliminar una versión que tiene una solicitud de promoción pendiente de aprobación.",
   "ja": "承認待ちの昇格リクエストがあるバージョンは削除できません。",
   "zh": "存在待审批升级请求的版本无法删除。"
  },
  "결재 상신 실패": {
   "en": "Failed to submit for approval",
   "es": "Error al enviar a aprobación",
   "ja": "承認の申請に失敗しました",
   "zh": "提交审批失败"
  },
  "결재 양식을 저장할 수 없습니다(제약 조건 위반).": {
   "en": "The approval form could not be saved (constraint violation).",
   "es": "No se puede guardar el formulario de aprobación (violación de restricción).",
   "ja": "承認フォームを保存できません(制約違反)。",
   "zh": "无法保存审批表单(违反约束条件)。"
  },
  "결재 요청 생성 호출 실패": {
   "en": "Failed to call approval request creation",
   "es": "Error al llamar a la creación de la solicitud de aprobación",
   "ja": "承認申請の作成呼び出しに失敗しました",
   "zh": "调用创建审批请求失败"
  },
  "결재 요청 응답에 id 가 없습니다.": {
   "en": "The approval request response has no id.",
   "es": "La respuesta de la solicitud de aprobación no contiene id.",
   "ja": "承認申請のレスポンスに id がありません。",
   "zh": "审批请求响应中没有 id。"
  },
  "결재 요청 제출 호출 실패": {
   "en": "Failed to call approval request submission",
   "es": "Error al llamar al envío de la solicitud de aprobación",
   "ja": "承認申請の提出呼び出しに失敗しました",
   "zh": "调用提交审批请求失败"
  },
  "결재선 단계를 읽지 못했습니다.": {
   "en": "Could not read the approval line steps.",
   "es": "No se pudieron leer los pasos de la línea de aprobación.",
   "ja": "承認ラインのステップを読み取れませんでした。",
   "zh": "无法读取审批流程的步骤。"
  },
  "결재선 서비스에 연결할 수 없어 가입 신청을 처리하지 못했습니다.": {
   "en": "Could not connect to the approval line service, so the sign-up request could not be processed.",
   "es": "No se pudo conectar con el servicio de línea de aprobación, por lo que no se pudo procesar la solicitud de registro.",
   "ja": "承認ラインサービスに接続できないため、登録申請を処理できませんでした。",
   "zh": "无法连接审批流程服务,因此未能处理注册申请。"
  },
  "결재선 응답 형식이 올바르지 않습니다.": {
   "en": "The approval line response format is invalid.",
   "es": "El formato de la respuesta de la línea de aprobación no es válido.",
   "ja": "承認ラインのレスポンス形式が正しくありません。",
   "zh": "审批流程的响应格式不正确。"
  },
  "결재할 단계가 남아 있지 않습니다.": {
   "en": "No approval steps remain.",
   "es": "No quedan pasos de aprobación.",
   "ja": "承認するステップが残っていません。",
   "zh": "没有剩余的审批步骤。"
  },
  "경로 인자에 '/' 나 '..' 를 쓸 수 없습니다.": {
   "en": "'/' and '..' are not allowed in path arguments.",
   "es": "No se permite usar '/' ni '..' en los argumentos de ruta.",
   "ja": "パス引数に '/' や '..' は使用できません。",
   "zh": "路径参数中不能使用 '/' 或 '..'。"
  },
  "경로에 빈 폴더 이름이나 . / .. 를 쓸 수 없습니다.": {
   "en": "Empty folder names, . and .. are not allowed in the path.",
   "es": "No se permiten nombres de carpeta vacíos ni . / .. en la ruta.",
   "ja": "パスに空のフォルダー名や . / .. は使用できません。",
   "zh": "路径中不能使用空文件夹名或 . / ..。"
  },
  "경로에 제어문자나 역슬래시를 쓸 수 없습니다.": {
   "en": "Control characters and backslashes are not allowed in the path.",
   "es": "No se permiten caracteres de control ni barras invertidas en la ruta.",
   "ja": "パスに制御文字やバックスラッシュは使用できません。",
   "zh": "路径中不能使用控制字符或反斜杠。"
  },
  "고른 취약점이 스캔 보고서에 없습니다.": {
   "en": "The selected vulnerability is not in the scan report.",
   "es": "La vulnerabilidad seleccionada no está en el informe de análisis.",
   "ja": "選択した脆弱性がスキャンレポートにありません。",
   "zh": "所选漏洞不在扫描报告中。"
  },
  "고칠 내용이 없습니다 — 이미 대상 버전 이상으로 올라가 있습니다.": {
   "en": "Nothing to fix — it is already at or above the target version.",
   "es": "No hay nada que corregir: ya está en la versión objetivo o en una superior.",
   "ja": "修正する内容がありません — すでに対象バージョン以上になっています。",
   "zh": "没有需要修复的内容 — 已经升级到目标版本或更高版本。"
  },
  "골드셋·평가 실행·감사 표본·캘리브레이션·게시 게이트 규칙을 관리할 수 있다.": {
   "en": "Can manage gold sets, evaluation runs, audit samples, calibration and publish gate rules.",
   "es": "Puede gestionar conjuntos de referencia, ejecuciones de evaluación, muestras de auditoría, calibración y reglas de la puerta de publicación.",
   "ja": "ゴールドセット・評価実行・監査サンプル・キャリブレーション・公開ゲートルールを管理できる。",
   "zh": "可以管理黄金集、评估运行、审计样本、校准和发布门禁规则。"
  },
  "공유 대상 id 중 존재하지 않는 프로젝트가 있습니다.": {
   "en": "Some of the share target ids refer to projects that do not exist.",
   "es": "Algunos de los id de destino para compartir corresponden a proyectos que no existen.",
   "ja": "共有先 id の中に存在しないプロジェクトがあります。",
   "zh": "共享目标 id 中有不存在的项目。"
  },
  "공유(shared) 게시판이 아닌 게시판(공지 등)에 글을 올릴 수 있다.": {
   "en": "Posts can be made to boards other than the shared board (such as announcements).",
   "es": "Se pueden publicar entradas en tableros que no sean el tablero compartido (shared), como los avisos.",
   "ja": "共有(shared)掲示板以外の掲示板(お知らせなど)に投稿できます。",
   "zh": "可以在非共享(shared)公告板(如公告等)上发帖。"
  },
  "관리자 계정은 관리자만 변경·삭제할 수 있습니다.": {
   "en": "Administrator accounts can only be modified or deleted by administrators.",
   "es": "Las cuentas de administrador solo pueden ser modificadas o eliminadas por administradores.",
   "ja": "管理者アカウントは管理者のみが変更・削除できます。",
   "zh": "管理员账户只能由管理员修改或删除。"
  },
  "관리자 계정을 찾을 수 없습니다.": {
   "en": "The administrator account could not be found.",
   "es": "No se encontró la cuenta de administrador.",
   "ja": "管理者アカウントが見つかりません。",
   "zh": "找不到管理员账户。"
  },
  "관리자 권한이 없어 복귀할 수 없습니다. 다시 로그인하세요.": {
   "en": "You do not have administrator privileges, so you cannot return. Please sign in again.",
   "es": "No tiene permisos de administrador, por lo que no puede volver. Inicie sesión de nuevo.",
   "ja": "管理者権限がないため復帰できません。再度ログインしてください。",
   "zh": "没有管理员权限,无法返回。请重新登录。"
  },
  "관리자 대리 접속 중에는 통합 인증(Keycloak)으로 로그인할 수 없습니다. 먼저 관리자로 복귀하세요.": {
   "en": "You cannot sign in with single sign-on (Keycloak) while impersonating a user. Please return to the administrator account first.",
   "es": "No puede iniciar sesión con autenticación unificada (Keycloak) durante un acceso delegado. Vuelva primero a la cuenta de administrador.",
   "ja": "管理者の代理接続中は統合認証(Keycloak)でログインできません。先に管理者に復帰してください。",
   "zh": "代理访问期间无法使用统一认证(Keycloak)登录。请先返回管理员身份。"
  },
  "관리자 수신자가 없습니다.": {
   "en": "There are no administrator recipients.",
   "es": "No hay destinatarios administradores.",
   "ja": "管理者の受信者がいません。",
   "zh": "没有管理员接收人。"
  },
  "관리자 승인을 기다리고 있습니다.": {
   "en": "Waiting for administrator approval.",
   "es": "Esperando la aprobación del administrador.",
   "ja": "管理者の承認を待っています。",
   "zh": "正在等待管理员批准。"
  },
  "관리자만 다른 사용자로 로그인할 수 있습니다.": {
   "en": "Only administrators can sign in as another user.",
   "es": "Solo los administradores pueden iniciar sesión como otro usuario.",
   "ja": "管理者のみが他のユーザーとしてログインできます。",
   "zh": "只有管理员才能以其他用户身份登录。"
  },
  "관리자만 수행할 수 있는 작업입니다.": {
   "en": "This operation can only be performed by administrators.",
   "es": "Esta operación solo puede ser realizada por administradores.",
   "ja": "管理者のみが実行できる操作です。",
   "zh": "此操作只有管理员才能执行。"
  },
  "권한을 등록·수정·삭제하고 Role 에 권한을 배정할 수 있다.": {
   "en": "Can register, modify and delete permissions, and assign permissions to Roles.",
   "es": "Permite registrar, modificar y eliminar permisos, y asignar permisos a los Role.",
   "ja": "権限の登録・変更・削除、および Role への権限の割り当てができます。",
   "zh": "可以注册、修改、删除权限,并为 Role 分配权限。"
  },
  "권한이 없습니다.": {
   "en": "You do not have permission.",
   "es": "No tiene permiso.",
   "ja": "権限がありません。",
   "zh": "没有权限。"
  },
  "그 이력에는 배포한 버전이 없습니다.": {
   "en": "There is no deployed version in that history.",
   "es": "Ese historial no contiene ninguna versión desplegada.",
   "ja": "その履歴にはデプロイしたバージョンがありません。",
   "zh": "该历史记录中没有已部署的版本。"
  },
  "그룹 경로가 너무 깊거나 깁니다.": {
   "en": "The group path is too deep or too long.",
   "es": "La ruta del grupo es demasiado profunda o demasiado larga.",
   "ja": "グループパスが深すぎるか長すぎます。",
   "zh": "分组路径层级过深或过长。"
  },
  "그룹을 자기 자신이나 하위 그룹 아래로 옮길 수 없습니다.": {
   "en": "A group cannot be moved under itself or one of its subgroups.",
   "es": "No se puede mover un grupo dentro de sí mismo ni de uno de sus subgrupos.",
   "ja": "グループを自分自身や下位グループの下に移動することはできません。",
   "zh": "不能将分组移动到其自身或其子分组之下。"
  },
  "그룹을 찾을 수 없습니다.": {
   "en": "The group could not be found.",
   "es": "No se encontró el grupo.",
   "ja": "グループが見つかりません。",
   "zh": "找不到该分组。"
  },
  "금칙어는 비어 있지 않은 문자열(100자 이하)이어야 합니다.": {
   "en": "A banned word must be a non-empty string (100 characters or fewer).",
   "es": "Una palabra prohibida debe ser una cadena no vacía (máximo 100 caracteres).",
   "ja": "禁止ワードは空でない文字列(100文字以下)である必要があります。",
   "zh": "禁用词必须是非空字符串(不超过 100 个字符)。"
  },
  "기대 답변과 정확히 일치": {
   "en": "Exactly matches the expected answer",
   "es": "Coincide exactamente con la respuesta esperada",
   "ja": "期待回答と完全一致",
   "zh": "与预期答案完全一致"
  },
  "기대 답변을 포함": {
   "en": "Contains the expected answer",
   "es": "Contiene la respuesta esperada",
   "ja": "期待回答を含む",
   "zh": "包含预期答案"
  },
  "기본 네임스페이스는 해제할 수 없습니다. 다른 곳을 기본으로 바꾼 뒤 해제하세요.": {
   "en": "The default namespace cannot be unset. Set another one as the default, then unset it.",
   "es": "No se puede desactivar el espacio de nombres predeterminado. Establezca otro como predeterminado y luego desactívelo.",
   "ja": "デフォルトの名前空間は解除できません。別のものをデフォルトに変更してから解除してください。",
   "zh": "无法取消默认命名空间。请先将其他命名空间设为默认,然后再取消。"
  },
  "기본 작업공간 네임스페이스 — 작업공간·스크립트 샌드박스에서 마운트": {
   "en": "Default workspace namespace — mounted in workspaces and script sandboxes",
   "es": "Espacio de nombres predeterminado del espacio de trabajo: se monta en los espacios de trabajo y en los entornos aislados de scripts",
   "ja": "デフォルトのワークスペース名前空間 — ワークスペース・スクリプトサンドボックスでマウントされます",
   "zh": "默认工作区命名空间 — 在工作区和脚本沙箱中挂载"
  },
  "기본 제공 세트는 고칠 수 없습니다 — 복사해서 쓰세요.": {
   "en": "Built-in sets cannot be modified — copy it and use the copy.",
   "es": "Los conjuntos integrados no se pueden modificar: cópielo y utilice la copia.",
   "ja": "組み込みセットは変更できません — コピーしてお使いください。",
   "zh": "内置集合无法修改 — 请复制后使用。"
  },
  "기준 레시피 형식이 아닙니다(opensim-sim-recipe/1) — 대화형 계산(ik·id)을 먼저 돌리세요.": {
   "en": "This is not a reference recipe format (opensim-sim-recipe/1) — run the interactive calculation (ik·id) first.",
   "es": "No es un formato de receta de referencia (opensim-sim-recipe/1): ejecute primero el cálculo interactivo (ik·id).",
   "ja": "基準レシピ形式ではありません(opensim-sim-recipe/1) — 先に対話型計算(ik・id)を実行してください。",
   "zh": "不是基准配方格式(opensim-sim-recipe/1) — 请先运行交互式计算(ik·id)。"
  },
  "기준범위를 하나 이상": {
   "en": "At least one reference range",
   "es": "Al menos un rango de referencia",
   "ja": "基準範囲を一つ以上",
   "zh": "至少一个参考范围"
  },
  "끝나지 않은 달은 마감할 수 없습니다.": {
   "en": "A month that has not ended cannot be closed.",
   "es": "No se puede cerrar un mes que aún no ha terminado.",
   "ja": "終わっていない月は締められません。",
   "zh": "尚未结束的月份无法结账。"
  },
  "끝난 실험은 바꿀 수 없습니다.": {
   "en": "A finished experiment cannot be changed.",
   "es": "No se puede modificar un experimento finalizado.",
   "ja": "終了した実験は変更できません。",
   "zh": "已结束的实验无法修改。"
  },
  "내 피드백이 없습니다.": {
   "en": "You have no feedback.",
   "es": "No tiene comentarios propios.",
   "ja": "自分のフィードバックがありません。",
   "zh": "没有您的反馈。"
  },
  "내려받기 링크가 만료되었습니다 — 화면에서 다시 내려받으세요.": {
   "en": "The download link has expired — please download again from the screen.",
   "es": "El enlace de descarga ha caducado: vuelva a descargar desde la pantalla.",
   "ja": "ダウンロードリンクの有効期限が切れました — 画面から再度ダウンロードしてください。",
   "zh": "下载链接已过期 — 请在页面上重新下载。"
  },
  "내려받기 링크가 올바르지 않습니다 — 데이터셋이 없습니다.": {
   "en": "The download link is invalid — the dataset does not exist.",
   "es": "El enlace de descarga no es válido: el conjunto de datos no existe.",
   "ja": "ダウンロードリンクが正しくありません — データセットが存在しません。",
   "zh": "下载链接无效 — 数据集不存在。"
  },
  "내려받기 링크가 올바르지 않습니다 — 링크가 바뀌었거나 그 사이 데이터셋의 공유·권한·마스킹 설정이 바뀌었습니다.": {
   "en": "The download link is invalid — the link has changed, or the dataset's sharing, permission or masking settings have changed in the meantime.",
   "es": "El enlace de descarga no es válido: el enlace ha cambiado o la configuración de uso compartido, permisos o enmascaramiento del conjunto de datos ha cambiado entretanto.",
   "ja": "ダウンロードリンクが正しくありません — リンクが変更されたか、その間にデータセットの共有・権限・マスキング設定が変更されました。",
   "zh": "下载链接无效 — 链接已变更,或数据集的共享、权限、脱敏设置在此期间已发生变化。"
  },
  "내려받기 링크가 올바르지 않습니다.": {
   "en": "The download link is invalid.",
   "es": "El enlace de descarga no es válido.",
   "ja": "ダウンロードリンクが正しくありません。",
   "zh": "下载链接无效。"
  },
  "내부 LLM 서빙이 유휴·기동 중이거나 사용자가 전환할 때 외부(퍼블릭) LLM 으로 요청을 보내도록 서빙별로 허용하거나 끈다. 허용돼도 개인정보가 든 요청은 외부로 나가지 않는다.": {
   "en": "Allows or disables, per serving, sending requests to an external (public) LLM when the internal LLM serving is idle, starting up, or the user switches. Even when allowed, requests containing personal information are not sent externally.",
   "es": "Permite o desactiva, por servicio, el envío de solicitudes a un LLM externo (público) cuando el servicio LLM interno está inactivo, iniciándose o el usuario cambia. Aunque esté permitido, las solicitudes que contengan datos personales no se envían al exterior.",
   "ja": "内部 LLM サービングがアイドル中・起動中の場合やユーザーが切り替えた場合に、外部(パブリック)LLM へリクエストを送るかどうかをサービングごとに許可または無効化します。許可されていても、個人情報を含むリクエストは外部へ送信されません。",
   "zh": "可按服务设置:当内部 LLM 服务处于空闲、启动中或用户切换时,是否允许将请求发送到外部(公共)LLM。即使允许,包含个人信息的请求也不会发送到外部。"
  },
  "내부 모델 서빙에는 external 을 설정할 수 없습니다.": {
   "en": "external cannot be set on an internal model serving.",
   "es": "No se puede establecer external en un servicio de modelos interno.",
   "ja": "内部モデルサービングには external を設定できません。",
   "zh": "内部模型服务不能设置 external。"
  },
  "내부 서버 오류가 발생했습니다.": {
   "en": "An internal server error occurred.",
   "es": "Se produjo un error interno del servidor.",
   "ja": "内部サーバーエラーが発生しました。",
   "zh": "发生内部服务器错误。"
  },
  "내부 서비스 전용 엔드포인트입니다.": {
   "en": "This endpoint is for internal services only.",
   "es": "Este endpoint es solo para servicios internos.",
   "ja": "内部サービス専用のエンドポイントです。",
   "zh": "此端点仅供内部服务使用。"
  },
  "내부 서빙 롤아웃은 modelVersionId(대상 버전)가 필요합니다.": {
   "en": "An internal serving rollout requires modelVersionId (the target version).",
   "es": "El despliegue progresivo de un servicio interno requiere modelVersionId (la versión de destino).",
   "ja": "内部サービングのロールアウトには modelVersionId(対象バージョン)が必要です。",
   "zh": "内部服务发布需要 modelVersionId(目标版本)。"
  },
  "내부 서빙을 다시 시작하는 중입니다.": {
   "en": "The internal serving is restarting.",
   "es": "El servicio interno se está reiniciando.",
   "ja": "内部サービングを再起動しています。",
   "zh": "内部服务正在重新启动。"
  },
  "내부 서빙이 유휴 상태에서 다시 시작하는 중입니다 — 잠시 후 다시 호출하세요(스트리밍 호출은 준비될 때까지 기다립니다).": {
   "en": "The internal serving is restarting from idle — please call again shortly (streaming calls wait until it is ready).",
   "es": "El servicio interno se está reiniciando desde el estado inactivo: vuelva a llamar en unos instantes (las llamadas en streaming esperan hasta que esté listo).",
   "ja": "内部サービングがアイドル状態から再起動中です — しばらくしてからもう一度呼び出してください(ストリーミング呼び出しは準備ができるまで待機します)。",
   "zh": "内部服务正在从空闲状态重新启动 — 请稍后再次调用(流式调用会等待至就绪)。"
  },
  "내부 서빙이 제때 준비되지 않았습니다.": {
   "en": "The internal serving was not ready in time.",
   "es": "El servicio interno no estuvo listo a tiempo.",
   "ja": "内部サービングが時間内に準備できませんでした。",
   "zh": "内部服务未能及时就绪。"
  },
  "내용이 비어 있습니다.": {
   "en": "The content is empty.",
   "es": "El contenido está vacío.",
   "ja": "内容が空です。",
   "zh": "内容为空。"
  },
  "네이버 id_token 에는 이메일이 없어서, 플랫폼이 네이버 프로필 API 응답을 OIDC 형식으로 바꿔 Keycloak 에 전달합니다.": {
   "en": "Naver's id_token has no email, so the platform converts the Naver profile API response into OIDC format and passes it to Keycloak.",
   "es": "El id_token de Naver no incluye el correo electrónico, por lo que la plataforma convierte la respuesta de la API de perfil de Naver al formato OIDC y la pasa a Keycloak.",
   "ja": "Naver の id_token にはメールアドレスがないため、プラットフォームが Naver プロフィール API のレスポンスを OIDC 形式に変換して Keycloak に渡します。",
   "zh": "Naver 的 id_token 中没有邮箱，因此平台会将 Naver 个人资料 API 的响应转换为 OIDC 格式后传给 Keycloak。"
  },
  "네이버 토큰이 유효하지 않습니다.": {
   "en": "The Naver token is not valid.",
   "es": "El token de Naver no es válido.",
   "ja": "Naver のトークンが有効ではありません。",
   "zh": "Naver 令牌无效。"
  },
  "네이버 프로필에 id 가 없습니다.": {
   "en": "The Naver profile has no id.",
   "es": "El perfil de Naver no contiene id.",
   "ja": "Naver のプロフィールに id がありません。",
   "zh": "Naver 个人资料中没有 id。"
  },
  "노드를 cordon/uncordon 해 새 파드 배치를 막거나 풀 수 있다.": {
   "en": "Can cordon/uncordon a node to block or allow scheduling of new pods.",
   "es": "Permite aplicar cordon/uncordon a un nodo para bloquear o permitir la asignación de nuevos pods.",
   "ja": "ノードを cordon/uncordon して、新しい Pod の配置を止めたり再開したりできます。",
   "zh": "可以对节点执行 cordon/uncordon,以禁止或允许调度新的 Pod。"
  },
  "노드를 찾을 수 없습니다.": {
   "en": "The node could not be found.",
   "es": "No se encontró el nodo.",
   "ja": "ノードが見つかりません。",
   "zh": "找不到该节点。"
  },
  "노드의 파드를 모두 내보내(drain) 유지보수 상태로 만들 수 있다.": {
   "en": "Can evict all pods from a node (drain) to put it into maintenance.",
   "es": "Permite expulsar todos los pods de un nodo (drain) para ponerlo en mantenimiento.",
   "ja": "ノードのすべての Pod を退避(drain)させ、メンテナンス状態にできます。",
   "zh": "可以驱逐节点上的所有 Pod(drain),使其进入维护状态。"
  },
  "다른 관리자로는 대리 접속할 수 없습니다.": {
   "en": "You cannot impersonate another administrator.",
   "es": "No puede acceder en nombre de otro administrador.",
   "ja": "他の管理者として代理接続することはできません。",
   "zh": "无法代理访问其他管理员。"
  },
  "다른 리소스가 참조 중이라 벤치마크를 삭제할 수 없습니다.": {
   "en": "The benchmark cannot be deleted because other resources reference it.",
   "es": "No se puede eliminar el benchmark porque otros recursos lo referencian.",
   "ja": "他のリソースが参照しているため、ベンチマークを削除できません。",
   "zh": "其他资源正在引用该基准测试,因此无法删除。"
  },
  "다른 사용자의 API 키를 조회·발급·폐기할 수 있다.": {
   "en": "Can view, issue and revoke other users' API keys.",
   "es": "Permite consultar, emitir y revocar las claves de API de otros usuarios.",
   "ja": "他のユーザーの API キーを参照・発行・失効できます。",
   "zh": "可以查看、签发和吊销其他用户的 API 密钥。"
  },
  "다른 사용자의 기억은 에이전트 관리자만 볼 수 있습니다.": {
   "en": "Other users' memories can only be viewed by agent administrators.",
   "es": "Los recuerdos de otros usuarios solo pueden verlos los administradores de agentes.",
   "ja": "他のユーザーの記憶はエージェント管理者のみが閲覧できます。",
   "zh": "其他用户的记忆只有智能体管理员才能查看。"
  },
  "다른 사용자의 대화입니다.": {
   "en": "This is another user's conversation.",
   "es": "Esta es la conversación de otro usuario.",
   "ja": "他のユーザーの会話です。",
   "zh": "这是其他用户的对话。"
  },
  "다른 사용자의 승인 요청은 에이전트 관리자만 볼 수 있습니다.": {
   "en": "Other users' approval requests can only be viewed by agent administrators.",
   "es": "Las solicitudes de aprobación de otros usuarios solo pueden verlas los administradores de agentes.",
   "ja": "他のユーザーの承認リクエストはエージェント管理者のみが閲覧できます。",
   "zh": "其他用户的审批请求只有智能体管理员才能查看。"
  },
  "다른 사용자의 정산서는 관리자 또는 전체 조회 권한자만 받을 수 있습니다.": {
   "en": "Other users' statements can only be obtained by administrators or users with permission to view all.",
   "es": "Los extractos de otros usuarios solo pueden obtenerlos los administradores o quienes tengan permiso de consulta global.",
   "ja": "他のユーザーの精算書は管理者または全体閲覧権限を持つユーザーのみが取得できます。",
   "zh": "其他用户的结算单只有管理员或拥有全部查看权限的用户才能获取。"
  },
  "다른 저장소 · 브랜치의 push": {
   "en": "Push to another repository or branch",
   "es": "Push a otro repositorio o rama",
   "ja": "別のリポジトリ・ブランチへの push",
   "zh": "推送到其他仓库或分支"
  },
  "다른 저장소 · 브랜치이거나, 끝나지 않았거나, 이미 맞춘 커밋의 CI": {
   "en": "CI for a commit on another repository or branch, not yet finished, or already matched",
   "es": "CI de un commit de otro repositorio o rama, aún no finalizado o ya sincronizado",
   "ja": "別のリポジトリ・ブランチ、未完了、またはすでに反映済みのコミットの CI",
   "zh": "针对其他仓库或分支、尚未结束或已对齐的提交的 CI"
  },
  "다른 클러스터에 붙을 설정(K8S_CLUSTER_SERVICE_URL)이 없습니다.": {
   "en": "There is no setting for connecting to another cluster (K8S_CLUSTER_SERVICE_URL).",
   "es": "No hay configuración para conectarse a otro clúster (K8S_CLUSTER_SERVICE_URL).",
   "ja": "別のクラスターに接続するための設定(K8S_CLUSTER_SERVICE_URL)がありません。",
   "zh": "没有连接其他集群的设置(K8S_CLUSTER_SERVICE_URL)。"
  },
  "다른 클러스터에는 작업 공간 실행·로그 조회·웹 터미널만 켤 수 있습니다(볼륨·샌드박스는 플랫폼 클러스터 전용).": {
   "en": "On other clusters, only workspace execution, log viewing and the web terminal can be enabled (volumes and sandboxes are for the platform cluster only).",
   "es": "En otros clústeres solo se pueden habilitar la ejecución de espacios de trabajo, la consulta de registros y el terminal web (los volúmenes y los entornos aislados son exclusivos del clúster de la plataforma).",
   "ja": "別のクラスターでは、ワークスペースの実行・ログ参照・Web ターミナルのみ有効にできます(ボリュームとサンドボックスはプラットフォームクラスター専用です)。",
   "zh": "在其他集群上只能启用工作区运行、日志查看和 Web 终端(卷和沙箱仅限平台集群)。"
  },
  "다른 클러스터의 작업 공간에는 볼륨을 붙일 수 없어 실행하지 않았습니다 — 볼륨 연결을 해제하세요.": {
   "en": "A volume cannot be attached to a workspace on another cluster, so it was not run — please detach the volume.",
   "es": "No se puede conectar un volumen a un espacio de trabajo de otro clúster, por lo que no se ejecutó: desconecte el volumen.",
   "ja": "別のクラスターのワークスペースにはボリュームを接続できないため、実行しませんでした — ボリュームの接続を解除してください。",
   "zh": "无法将卷挂载到其他集群的工作区,因此未运行 — 请取消卷的挂载。"
  },
  "다른 클러스터의 작업 공간에는 볼륨을 연결할 수 없습니다 — 볼륨은 플랫폼 클러스터에만 만들어집니다.": {
   "en": "A volume cannot be attached to a workspace on another cluster — volumes are created only on the platform cluster.",
   "es": "No se puede conectar un volumen a un espacio de trabajo de otro clúster: los volúmenes solo se crean en el clúster de la plataforma.",
   "ja": "別のクラスターのワークスペースにはボリュームを接続できません — ボリュームはプラットフォームクラスターにのみ作成されます。",
   "zh": "无法将卷挂载到其他集群的工作区 — 卷只会在平台集群上创建。"
  },
  "단가를 찾을 수 없습니다.": {
   "en": "The unit price could not be found.",
   "es": "No se encontró la tarifa unitaria.",
   "ja": "単価が見つかりません。",
   "zh": "找不到单价。"
  },
  "대리 접속 중에는 API 키를 발급할 수 없습니다.": {
   "en": "API keys cannot be issued while impersonating a user.",
   "es": "No se pueden emitir claves de API durante un acceso delegado.",
   "ja": "代理接続中は API キーを発行できません。",
   "zh": "代理访问期间无法签发 API 密钥。"
  },
  "대리 접속 중에는 다른 사용자로 접속할 수 없습니다. 먼저 관리자로 복귀하세요.": {
   "en": "You cannot connect as another user while impersonating. Please return to the administrator account first.",
   "es": "No puede conectarse como otro usuario durante un acceso delegado. Vuelva primero a la cuenta de administrador.",
   "ja": "代理接続中は他のユーザーとして接続できません。先に管理者に復帰してください。",
   "zh": "代理访问期间无法以其他用户身份访问。请先返回管理员身份。"
  },
  "대리 접속 중에는 비밀번호를 바꿀 수 없습니다.": {
   "en": "The password cannot be changed while impersonating a user.",
   "es": "No se puede cambiar la contraseña durante un acceso delegado.",
   "ja": "代理接続中はパスワードを変更できません。",
   "zh": "代理访问期间无法修改密码。"
  },
  "대리 접속 중이 아닙니다.": {
   "en": "You are not impersonating a user.",
   "es": "No está en un acceso delegado.",
   "ja": "代理接続中ではありません。",
   "zh": "当前不在代理访问状态。"
  },
  "대상 경로가 올바르지 않습니다.": {
   "en": "The target path is not valid.",
   "es": "La ruta de destino no es válida.",
   "ja": "対象パスが正しくありません。",
   "zh": "目标路径无效。"
  },
  "대상 모델이 현재 모델과 같습니다.": {
   "en": "The target model is the same as the current model.",
   "es": "El modelo de destino es el mismo que el modelo actual.",
   "ja": "対象モデルが現在のモデルと同じです。",
   "zh": "目标模型与当前模型相同。"
  },
  "대상 버전의 git 저장소를 확인할 수 없습니다.": {
   "en": "The git repository of the target version could not be verified.",
   "es": "No se pudo verificar el repositorio git de la versión de destino.",
   "ja": "対象バージョンの git リポジトリを確認できません。",
   "zh": "无法确认目标版本的 git 仓库。"
  },
  "대상 버전이 현재 버전과 같습니다.": {
   "en": "The target version is the same as the current version.",
   "es": "La versión de destino es la misma que la versión actual.",
   "ja": "対象バージョンが現在のバージョンと同じです。",
   "zh": "目标版本与当前版本相同。"
  },
  "대상 스크립트가 없어 실행할 수 없습니다.": {
   "en": "The target script does not exist, so it cannot be run.",
   "es": "El script de destino no existe, por lo que no se puede ejecutar.",
   "ja": "対象スクリプトがないため実行できません。",
   "zh": "目标脚本不存在,无法运行。"
  },
  "대상을 찾을 수 없습니다.": {
   "en": "The target could not be found.",
   "es": "No se encontró el destino.",
   "ja": "対象が見つかりません。",
   "zh": "找不到目标。"
  },
  "대체 서빙은 외부 LLM 서빙이어야 합니다.": {
   "en": "The fallback serving must be an external LLM serving.",
   "es": "El servicio de respaldo debe ser un servicio LLM externo.",
   "ja": "代替サービングは外部 LLM サービングである必要があります。",
   "zh": "备用服务必须是外部 LLM 服务。"
  },
  "대화 저장소가 구성되지 않았습니다.": {
   "en": "The conversation store is not configured.",
   "es": "El almacén de conversaciones no está configurado.",
   "ja": "会話ストアが構成されていません。",
   "zh": "未配置对话存储。"
  },
  "대화를 찾을 수 없습니다.": {
   "en": "The conversation could not be found.",
   "es": "No se encontró la conversación.",
   "ja": "会話が見つかりません。",
   "zh": "找不到该对话。"
  },
  "데이터셋 루트에 reference-ranges-<판>.json 이 없습니다.": {
   "en": "There is no reference-ranges-<version>.json at the dataset root.",
   "es": "No existe reference-ranges-<versión>.json en la raíz del conjunto de datos.",
   "ja": "データセットのルートに reference-ranges-<版>.json がありません。",
   "zh": "数据集根目录下没有 reference-ranges-<版本>.json。"
  },
  "데이터셋 저장소가 없습니다.": {
   "en": "There is no dataset repository.",
   "es": "No existe un repositorio del conjunto de datos.",
   "ja": "データセットのリポジトリがありません。",
   "zh": "没有数据集仓库。"
  },
  "데이터셋 조회 실패": {
   "en": "Failed to look up the dataset",
   "es": "Error al consultar el conjunto de datos",
   "ja": "データセットの取得に失敗しました",
   "zh": "查询数据集失败"
  },
  "데이터셋 파일 조회 실패": {
   "en": "Failed to look up the dataset file",
   "es": "Error al consultar el archivo del conjunto de datos",
   "ja": "データセットファイルの取得に失敗しました",
   "zh": "查询数据集文件失败"
  },
  "데이터셋에 오브젝트 스토리지 연결 정보가 없습니다.": {
   "en": "The dataset has no object storage connection information.",
   "es": "El conjunto de datos no tiene información de conexión al almacenamiento de objetos.",
   "ja": "データセットにオブジェクトストレージの接続情報がありません。",
   "zh": "数据集没有对象存储连接信息。"
  },
  "데이터셋은 만든 사람이나 관리자만 바꿀 수 있습니다 — 공유·같은 프로젝트 멤버는 보기만 합니다.": {
   "en": "A dataset can only be changed by its creator or an administrator — shared and same-project members have view-only access.",
   "es": "Un conjunto de datos solo puede ser modificado por su creador o un administrador; los miembros con acceso compartido o del mismo proyecto solo pueden verlo.",
   "ja": "データセットは作成者または管理者のみが変更できます — 共有・同じプロジェクトのメンバーは閲覧のみ可能です。",
   "zh": "数据集只有创建者或管理员才能修改 — 共享用户和同一项目的成员只能查看。"
  },
  "데이터셋을 찾을 수 없습니다.": {
   "en": "The dataset could not be found.",
   "es": "No se encontró el conjunto de datos.",
   "ja": "データセットが見つかりません。",
   "zh": "找不到该数据集。"
  },
  "도구 게이트웨이(toolgateway-service)의 카탈로그·도구·권한 정책을 변경하고 모든 호출 이력과 감사 기록을 조회할 수 있다.": {
   "en": "Can change the catalog, tool and permission policies of the tool gateway (toolgateway-service) and view all call history and audit records.",
   "es": "Permite modificar el catálogo, las herramientas y las políticas de permisos de la pasarela de herramientas (toolgateway-service) y consultar todo el historial de llamadas y los registros de auditoría.",
   "ja": "ツールゲートウェイ(toolgateway-service)のカタログ・ツール・権限ポリシーを変更し、すべての呼び出し履歴と監査記録を参照できます。",
   "zh": "可以修改工具网关(toolgateway-service)的目录、工具和权限策略,并查看所有调用历史和审计记录。"
  },
  "도구 게이트웨이의 연결 주소가 설정되지 않았습니다.": {
   "en": "The connection address of the tool gateway is not set.",
   "es": "No se ha configurado la dirección de conexión de la pasarela de herramientas.",
   "ja": "ツールゲートウェイの接続先アドレスが設定されていません。",
   "zh": "未设置工具网关的连接地址。"
  },
  "도구 정책에는 catalogId 가 필요합니다.": {
   "en": "A tool policy requires catalogId.",
   "es": "Una política de herramienta requiere catalogId.",
   "ja": "ツールポリシーには catalogId が必要です。",
   "zh": "工具策略需要 catalogId。"
  },
  "도는 실행이 있어 종류를 바꿀 수 없습니다.": {
   "en": "The type cannot be changed because there are running executions.",
   "es": "No se puede cambiar el tipo porque hay ejecuciones en curso.",
   "ja": "実行中のものがあるため、種類を変更できません。",
   "zh": "存在正在运行的执行,无法更改类型。"
  },
  "동의 화면이 '테스트' 상태면 테스트 사용자로 등록된 계정만 로그인됩니다. 사내 Google Workspace 라면 '내부' 로 두면 도메인 전체가 쓸 수 있습니다.": {
   "en": "If the consent screen is in 'Testing' status, only accounts registered as test users can log in. For a company Google Workspace, setting it to 'Internal' lets the whole domain use it.",
   "es": "Si la pantalla de consentimiento está en estado 'Prueba', solo pueden iniciar sesión las cuentas registradas como usuarios de prueba. En un Google Workspace de la empresa, si se establece en 'Interno', todo el dominio puede usarla.",
   "ja": "同意画面が「テスト」状態の場合、テストユーザーとして登録したアカウントのみログインできます。社内の Google Workspace なら「内部」にするとドメイン全体で使えます。",
   "zh": "如果同意屏幕处于“测试”状态，只有注册为测试用户的账号才能登录。如果是公司内部的 Google Workspace，设为“内部”即可让整个域使用。"
  },
  "되돌릴 이전 버전이 없습니다.": {
   "en": "There is no previous version to roll back to.",
   "es": "No hay una versión anterior a la que revertir.",
   "ja": "元に戻せる以前のバージョンがありません。",
   "zh": "没有可回滚的上一个版本。"
  },
  "등록되지 않은 webhook 입니다.": {
   "en": "This webhook is not registered.",
   "es": "Este webhook no está registrado.",
   "ja": "登録されていない webhook です。",
   "zh": "未注册的 webhook。"
  },
  "등록되지 않은 클러스터입니다.": {
   "en": "This cluster is not registered.",
   "es": "Este clúster no está registrado.",
   "ja": "登録されていないクラスターです。",
   "zh": "未注册的集群。"
  },
  "등록된 kubeconfig 가 없습니다.": {
   "en": "No kubeconfig is registered.",
   "es": "No hay ningún kubeconfig registrado.",
   "ja": "登録された kubeconfig がありません。",
   "zh": "没有已注册的 kubeconfig。"
  },
  "등록된 kubeconfig 가 없습니다. 클러스터 수정에서 kubeconfig 를 등록하세요.": {
   "en": "No kubeconfig is registered. Please register a kubeconfig in the cluster settings.",
   "es": "No hay ningún kubeconfig registrado. Registre un kubeconfig al editar el clúster.",
   "ja": "登録された kubeconfig がありません。クラスターの編集で kubeconfig を登録してください。",
   "zh": "没有已注册的 kubeconfig。请在编辑集群时注册 kubeconfig。"
  },
  "등록된 호출 주소가 없습니다.": {
   "en": "There is no registered call address.",
   "es": "No hay ninguna dirección de llamada registrada.",
   "ja": "登録された呼び出しアドレスがありません。",
   "zh": "没有已注册的调用地址。"
  },
  "등록할 지식 id(위 목록 중 하나)": {
   "en": "Knowledge id to register (one from the list above)",
   "es": "id del conocimiento a registrar (uno de la lista anterior)",
   "ja": "登録するナレッジ id(上記の一覧のいずれか)",
   "zh": "要注册的知识 id(上述列表中的一个)"
  },
  "디렉터리가 아닙니다.": {
   "en": "This is not a directory.",
   "es": "No es un directorio.",
   "ja": "ディレクトリではありません。",
   "zh": "不是目录。"
  },
  "디렉터리는 편집할 수 없습니다.": {
   "en": "A directory cannot be edited.",
   "es": "No se puede editar un directorio.",
   "ja": "ディレクトリは編集できません。",
   "zh": "目录无法编辑。"
  },
  "디렉터리에는 저장할 수 없습니다.": {
   "en": "Cannot save to a directory.",
   "es": "No se puede guardar en un directorio.",
   "ja": "ディレクトリには保存できません。",
   "zh": "无法保存到目录。"
  },
  "디버그 세션이 아닌 실행에는 차례를 보낼 수 없습니다.": {
   "en": "A turn cannot be sent to an execution that is not a debug session.",
   "es": "No se puede enviar un turno a una ejecución que no es una sesión de depuración.",
   "ja": "デバッグセッションではない実行にはターンを送信できません。",
   "zh": "无法向非调试会话的执行发送回合。"
  },
  "라벨 버전에서 표 형식 파일을 찾지 못했습니다 — 라벨 파일 경로를 확인하세요.": {
   "en": "No tabular file was found in the label version — please check the label file path.",
   "es": "No se encontró ningún archivo tabular en la versión de etiquetas: compruebe la ruta del archivo de etiquetas.",
   "ja": "ラベルバージョンに表形式ファイルが見つかりません — ラベルファイルのパスを確認してください。",
   "zh": "在标注版本中未找到表格格式文件 — 请检查标注文件路径。"
  },
  "라벨링 프로젝트가 아직 준비되지 않았습니다.": {
   "en": "The labeling project is not ready yet.",
   "es": "El proyecto de etiquetado aún no está listo.",
   "ja": "ラベリングプロジェクトはまだ準備ができていません。",
   "zh": "标注项目尚未准备就绪。"
  },
  "라벨링 프로젝트를 찾을 수 없습니다.": {
   "en": "The labeling project could not be found.",
   "es": "No se encontró el proyecto de etiquetado.",
   "ja": "ラベリングプロジェクトが見つかりません。",
   "zh": "找不到标注项目。"
  },
  "런을 찾을 수 없습니다.": {
   "en": "The run could not be found.",
   "es": "No se encontró la ejecución.",
   "ja": "ランが見つかりません。",
   "zh": "找不到该运行。"
  },
  "런타임 계약 경로(v1/...)만 부를 수 있습니다.": {
   "en": "Only runtime contract paths (v1/...) can be called.",
   "es": "Solo se pueden llamar rutas del contrato de runtime (v1/...).",
   "ja": "ランタイム契約パス(v1/...)のみ呼び出せます。",
   "zh": "只能调用运行时契约路径(v1/...)。"
  },
  "런타임 프로젝트에 에이전트 이미지가 쓰는 파일이 없습니다: ": {
   "en": "The runtime project is missing files used by the agent image: ",
   "es": "Al proyecto de runtime le faltan archivos que usa la imagen del agente: ",
   "ja": "ランタイムプロジェクトにエージェントイメージが使用するファイルがありません: ",
   "zh": "运行时项目中缺少智能体镜像所使用的文件:"
  },
  "런타임에서 찾을 수 없습니다.": {
   "en": "It could not be found in the runtime.",
   "es": "No se encontró en el runtime.",
   "ja": "ランタイムで見つかりません。",
   "zh": "在运行时中找不到。"
  },
  "런타임의 실행 이미지를 확인할 수 없습니다(런타임 관리에서 이미지를 지정하세요).": {
   "en": "The runtime's execution image could not be determined (specify an image in runtime management).",
   "es": "No se pudo determinar la imagen de ejecución del runtime (especifique una imagen en la gestión de runtimes).",
   "ja": "ランタイムの実行イメージを確認できません(ランタイム管理でイメージを指定してください)。",
   "zh": "无法确认运行时的执行镜像(请在运行时管理中指定镜像)。"
  },
  "런타임의 실행 이미지를 확인할 수 없습니다.": {
   "en": "The runtime's execution image could not be determined.",
   "es": "No se pudo determinar la imagen de ejecución del runtime.",
   "ja": "ランタイムの実行イメージを確認できません。",
   "zh": "无法确认运行时的执行镜像。"
  },
  "로그 스트림이 끊겼습니다.": {
   "en": "The log stream was disconnected.",
   "es": "Se interrumpió el flujo de registros.",
   "ja": "ログストリームが切断されました。",
   "zh": "日志流已中断。"
  },
  "로그 저장소가 이 환경에서는 꺼져 있습니다.": {
   "en": "The log store is turned off in this environment.",
   "es": "El almacén de registros está desactivado en este entorno.",
   "ja": "ログストアはこの環境では無効になっています。",
   "zh": "日志存储在此环境中已关闭。"
  },
  "로그인 방식이 바뀌었습니다. 다시 로그인해 주세요.": {
   "en": "The sign-in method has changed. Please sign in again.",
   "es": "El método de inicio de sesión ha cambiado. Inicie sesión de nuevo.",
   "ja": "ログイン方式が変更されました。再度ログインしてください。",
   "zh": "登录方式已变更。请重新登录。"
  },
  "로그인 방식이 에이전트 웹 회원이고 회원 저장소가 Keycloak 일 때만 씁니다.": {
   "en": "Used only when the sign-in method is agent web member and the member store is Keycloak.",
   "es": "Solo se usa cuando el método de inicio de sesión es miembro web de agentes y el almacén de miembros es Keycloak.",
   "ja": "ログイン方式がエージェント Web 会員で、会員ストアが Keycloak の場合にのみ使用します。",
   "zh": "仅在登录方式为智能体网页会员且会员存储为 Keycloak 时使用。"
  },
  "로그인 요청이 맞지 않습니다(nonce). 다시 시도해 주세요.": {
   "en": "The sign-in request does not match (nonce). Please try again.",
   "es": "La solicitud de inicio de sesión no coincide (nonce). Inténtelo de nuevo.",
   "ja": "ログインリクエストが一致しません(nonce)。もう一度お試しください。",
   "zh": "登录请求不匹配(nonce)。请重试。"
  },
  "로그인 요청이 올바르지 않습니다.": {
   "en": "The sign-in request is not valid.",
   "es": "La solicitud de inicio de sesión no es válida.",
   "ja": "ログインリクエストが正しくありません。",
   "zh": "登录请求无效。"
  },
  "로그인을 처리하지 못했습니다.": {
   "en": "The sign-in could not be processed.",
   "es": "No se pudo procesar el inicio de sesión.",
   "ja": "ログインを処理できませんでした。",
   "zh": "未能处理登录。"
  },
  "로그인이 필요합니다.": {
   "en": "Sign-in is required.",
   "es": "Es necesario iniciar sesión.",
   "ja": "ログインが必要です。",
   "zh": "需要登录。"
  },
  "로컬 하네스 모드가 아닙니다.": {
   "en": "This is not local harness mode.",
   "es": "No está en modo de arnés local.",
   "ja": "ローカルハーネスモードではありません。",
   "zh": "当前不是本地 harness 模式。"
  },
  "롤아웃은 같은 모델의 다른 버전으로만 할 수 있습니다.": {
   "en": "A rollout can only be done to a different version of the same model.",
   "es": "El despliegue progresivo solo puede hacerse hacia otra versión del mismo modelo.",
   "ja": "ロールアウトは同じモデルの別のバージョンにのみ行えます。",
   "zh": "发布只能针对同一模型的其他版本进行。"
  },
  "롤아웃을 찾을 수 없습니다.": {
   "en": "The rollout could not be found.",
   "es": "No se encontró el despliegue progresivo.",
   "ja": "ロールアウトが見つかりません。",
   "zh": "找不到该发布。"
  },
  "리소스 브라우저에서 대상 클러스터의 오브젝트(Secret 포함)를 YAML 로 생성·수정·삭제할 수 있다.": {
   "en": "Can create, modify and delete objects (including Secrets) in the target cluster as YAML from the resource browser.",
   "es": "Permite crear, modificar y eliminar mediante YAML los objetos del clúster de destino (incluidos los Secret) desde el explorador de recursos.",
   "ja": "リソースブラウザーで、対象クラスターのオブジェクト(Secret を含む)を YAML で作成・変更・削除できます。",
   "zh": "可以在资源浏览器中以 YAML 创建、修改和删除目标集群的对象(包括 Secret)。"
  },
  "리소스 편집": {
   "en": "Edit resources",
   "es": "Editar recursos",
   "ja": "リソースの編集",
   "zh": "编辑资源"
  },
  "링크가 올바르지 않거나 만료되었습니다.": {
   "en": "The link is invalid or has expired.",
   "es": "El enlace no es válido o ha caducado.",
   "ja": "リンクが正しくないか、有効期限が切れています。",
   "zh": "链接无效或已过期。"
  },
  "링크가 올바르지 않거나 만료되었습니다. 다시 요청해 주세요.": {
   "en": "The link is invalid or has expired. Please request it again.",
   "es": "El enlace no es válido o ha caducado. Solicítelo de nuevo.",
   "ja": "リンクが正しくないか、有効期限が切れています。もう一度リクエストしてください。",
   "zh": "链接无效或已过期。请重新申请。"
  },
  "링크로컬 주소는 호출할 수 없습니다.": {
   "en": "Link-local addresses cannot be called.",
   "es": "No se pueden llamar direcciones de enlace local.",
   "ja": "リンクローカルアドレスは呼び出せません。",
   "zh": "无法调用链路本地地址。"
  },
  "마감 기록이 없습니다.": {
   "en": "There is no closing record.",
   "es": "No hay registro de cierre.",
   "ja": "締め記録がありません。",
   "zh": "没有结账记录。"
  },
  "마스킹된 본문은 편집해 저장할 수 없습니다(원본 열람 권한이 필요합니다).": {
   "en": "Masked content cannot be edited and saved (permission to view the original is required).",
   "es": "El contenido enmascarado no se puede editar ni guardar (se requiere permiso para ver el original).",
   "ja": "マスキングされた本文は編集して保存できません(原本の閲覧権限が必要です)。",
   "zh": "经脱敏的正文无法编辑并保存(需要查看原文的权限)。"
  },
  "마스킹이 걸린 데이터셋을 원본 그대로 미리보기·다운로드할 수 있다.": {
   "en": "Can preview and download datasets with masking applied in their original, unmasked form.",
   "es": "Permite previsualizar y descargar, en su forma original, los conjuntos de datos con enmascaramiento.",
   "ja": "マスキングが適用されたデータセットを、原本のままプレビュー・ダウンロードできます。",
   "zh": "可以按原样预览和下载已应用脱敏的数据集。"
  },
  "마스킹이 적용된 데이터셋은 원문 다운로드가 제한됩니다 — 미리보기(마스킹)만 볼 수 있습니다.": {
   "en": "Downloading the original of a masked dataset is restricted — only the masked preview can be viewed.",
   "es": "La descarga del original de un conjunto de datos enmascarado está restringida: solo se puede ver la vista previa (enmascarada).",
   "ja": "マスキングが適用されたデータセットは原本のダウンロードが制限されています — プレビュー(マスキング済み)のみ参照できます。",
   "zh": "已应用脱敏的数据集限制下载原文 — 只能查看预览(已脱敏)。"
  },
  "마운트 경로는 /로 시작해야 합니다(예: /mnt/data).": {
   "en": "The mount path must start with / (e.g. /mnt/data).",
   "es": "La ruta de montaje debe empezar por / (p. ej., /mnt/data).",
   "ja": "マウントパスは / で始まる必要があります(例: /mnt/data)。",
   "zh": "挂载路径必须以 / 开头(例如 /mnt/data)。"
  },
  "마커 단위는 mm/m": {
   "en": "Marker unit is mm/m",
   "es": "La unidad de marcadores es mm/m",
   "ja": "マーカー単位は mm/m",
   "zh": "标记单位为 mm/m"
  },
  "만든 사람·관리자만 고칠 수 있습니다.": {
   "en": "Only the creator or an administrator can modify this.",
   "es": "Solo el creador o un administrador puede modificarlo.",
   "ja": "作成者または管理者のみが変更できます。",
   "zh": "只有创建者或管理员才能修改。"
  },
  "만든 사용자를 찾지 못했습니다.": {
   "en": "The creating user could not be found.",
   "es": "No se encontró al usuario creador.",
   "ja": "作成したユーザーが見つかりません。",
   "zh": "找不到创建者。"
  },
  "머티리얼라이즈된 피처 뷰의 엔티티는 바꿀 수 없습니다 — 새 피처 뷰를 만드세요.": {
   "en": "The entity of a materialized feature view cannot be changed — please create a new feature view.",
   "es": "No se puede cambiar la entidad de una vista de características materializada: cree una nueva vista de características.",
   "ja": "マテリアライズ済みのフィーチャービューのエンティティは変更できません — 新しいフィーチャービューを作成してください。",
   "zh": "已物化的特征视图的实体无法更改 — 请创建新的特征视图。"
  },
  "멈춘 환경이나 오류 난 환경만 시작할 수 있습니다.": {
   "en": "Only stopped environments or environments in error can be started.",
   "es": "Solo se pueden iniciar los entornos detenidos o con error.",
   "ja": "停止中の環境またはエラーになった環境のみ開始できます。",
   "zh": "只有已停止或出错的环境才能启动。"
  },
  "메뉴 트리 깊이가 너무 깊습니다.": {
   "en": "The menu tree is too deep.",
   "es": "El árbol de menús es demasiado profundo.",
   "ja": "メニューツリーの階層が深すぎます。",
   "zh": "菜单树层级过深。"
  },
  "메타데이터 주소는 호출할 수 없습니다.": {
   "en": "Metadata addresses cannot be called.",
   "es": "No se pueden llamar direcciones de metadatos.",
   "ja": "メタデータアドレスは呼び出せません。",
   "zh": "无法调用元数据地址。"
  },
  "멤버 신청은 개발환경 소유자 또는 관리자 멤버만 처리할 수 있습니다.": {
   "en": "Member requests can only be handled by the dev environment owner or an administrator member.",
   "es": "Las solicitudes de miembros solo pueden ser tramitadas por el propietario del entorno de desarrollo o por un miembro administrador.",
   "ja": "メンバー申請は開発環境のオーナーまたは管理者メンバーのみが処理できます。",
   "zh": "成员申请只能由开发环境所有者或管理员成员处理。"
  },
  "명령이 실패했습니다.": {
   "en": "The command failed.",
   "es": "El comando falló.",
   "ja": "コマンドが失敗しました。",
   "zh": "命令执行失败。"
  },
  "모델 저장소 연동이 설정되지 않았습니다.": {
   "en": "The model repository integration is not configured.",
   "es": "La integración con el repositorio de modelos no está configurada.",
   "ja": "モデルリポジトリ連携が設定されていません。",
   "zh": "未配置模型仓库集成。"
  },
  "모델서빙 응답이 중간에 끊겼습니다.": {
   "en": "The model serving response was cut off midway.",
   "es": "La respuesta del servicio de modelos se interrumpió a mitad de camino.",
   "ja": "モデルサービングのレスポンスが途中で切断されました。",
   "zh": "模型服务的响应在中途中断。"
  },
  "모델서빙 호출 주소(MODEL_SERVING_SERVICE_URL)가 설정되지 않아 응답을 생성할 수 없습니다.": {
   "en": "The model serving call address (MODEL_SERVING_SERVICE_URL) is not set, so a response cannot be generated.",
   "es": "No se ha configurado la dirección de llamada del servicio de modelos (MODEL_SERVING_SERVICE_URL), por lo que no se puede generar una respuesta.",
   "ja": "モデルサービングの呼び出しアドレス(MODEL_SERVING_SERVICE_URL)が設定されていないため、応答を生成できません。",
   "zh": "未设置模型服务调用地址(MODEL_SERVING_SERVICE_URL),因此无法生成响应。"
  },
  "모델의 git 저장소를 확인할 수 없습니다 — git 모델만 내부 서빙으로 실행할 수 있습니다.": {
   "en": "The model's git repository could not be verified — only git models can run on internal serving.",
   "es": "No se pudo verificar el repositorio git del modelo: solo los modelos git pueden ejecutarse en el servicio interno.",
   "ja": "モデルの git リポジトリを確認できません — git モデルのみ内部サービングで実行できます。",
   "zh": "无法确认模型的 git 仓库 — 只有 git 模型才能通过内部服务运行。"
  },
  "모델이 본문 없는 응답을 돌려주었습니다. 잠시 후 다시 시도해 주세요.": {
   "en": "The model returned a response with no body. Please try again shortly.",
   "es": "El modelo devolvió una respuesta sin contenido. Inténtelo de nuevo en unos instantes.",
   "ja": "モデルが本文のない応答を返しました。しばらくしてからもう一度お試しください。",
   "zh": "模型返回了没有正文的响应。请稍后重试。"
  },
  "문서 이름(선택 — 없으면 파일 이름). 같은 이름 문서가 있으면 갱신된다.": {
   "en": "Document name (optional — defaults to the file name). If a document with the same name exists, it is updated.",
   "es": "Nombre del documento (opcional; si se omite, se usa el nombre del archivo). Si existe un documento con el mismo nombre, se actualiza.",
   "ja": "ドキュメント名(任意 — 省略するとファイル名)。同じ名前のドキュメントがある場合は更新されます。",
   "zh": "文档名称(可选 — 缺省为文件名)。若已有同名文档,则会更新。"
  },
  "문헌값은 phenotype_spec 또는 reference_ranges 만 있습니다.": {
   "en": "The only reference values are phenotype_spec or reference_ranges.",
   "es": "Los valores de referencia bibliográfica solo pueden ser phenotype_spec o reference_ranges.",
   "ja": "文献値は phenotype_spec または reference_ranges のみです。",
   "zh": "文献值只有 phenotype_spec 或 reference_ranges。"
  },
  "바꿀 값(shareType)이 없습니다.": {
   "en": "There is no value to change (shareType).",
   "es": "No hay ningún valor que cambiar (shareType).",
   "ja": "変更する値(shareType)がありません。",
   "zh": "没有要更改的值(shareType)。"
  },
  "바꿀 런타임 이미지가 없습니다 — 이미지 관리에서 이 종류의 런타임 이미지를 확인하세요.": {
   "en": "There is no runtime image to switch to — check the runtime images of this type in image management.",
   "es": "No hay ninguna imagen de runtime a la que cambiar: compruebe las imágenes de runtime de este tipo en la gestión de imágenes.",
   "ja": "切り替えるランタイムイメージがありません — イメージ管理でこの種類のランタイムイメージを確認してください。",
   "zh": "没有可切换的运行时镜像 — 请在镜像管理中确认此类型的运行时镜像。"
  },
  "반출 요청을 찾을 수 없습니다.": {
   "en": "The export request could not be found.",
   "es": "No se encontró la solicitud de exportación.",
   "ja": "持ち出しリクエストが見つかりません。",
   "zh": "找不到导出请求。"
  },
  "배치 실행기를 만들 기준 Deployment 를 찾지 못했습니다.": {
   "en": "The base Deployment for creating the batch runner could not be found.",
   "es": "No se encontró el Deployment base para crear el ejecutor por lotes.",
   "ja": "バッチ実行器を作成するための基準 Deployment が見つかりません。",
   "zh": "找不到用于创建批处理执行器的基准 Deployment。"
  },
  "배치 요청자가 사용자가 아니어서 IAM 위임 토큰을 받을 수 없습니다.": {
   "en": "An IAM delegated token cannot be obtained because the batch requester is not a user.",
   "es": "No se puede obtener un token delegado de IAM porque el solicitante del lote no es un usuario.",
   "ja": "バッチの依頼者がユーザーではないため、IAM 委任トークンを取得できません。",
   "zh": "批处理请求者不是用户,无法获取 IAM 委托令牌。"
  },
  "배치를 찾을 수 없습니다.": {
   "en": "The batch could not be found.",
   "es": "No se encontró el lote.",
   "ja": "バッチが見つかりません。",
   "zh": "找不到该批处理。"
  },
  "배포 관리 서비스가 배포 id 를 돌려주지 않았습니다.": {
   "en": "The deployment management service did not return a deployment id.",
   "es": "El servicio de gestión de despliegues no devolvió un id de despliegue.",
   "ja": "デプロイ管理サービスがデプロイ id を返しませんでした。",
   "zh": "部署管理服务未返回部署 id。"
  },
  "배포 관리 서비스에 연결할 수 없습니다.": {
   "en": "Could not connect to the deployment management service.",
   "es": "No se pudo conectar con el servicio de gestión de despliegues.",
   "ja": "デプロイ管理サービスに接続できません。",
   "zh": "无法连接到部署管理服务。"
  },
  "배포 관리가 배포 id 를 돌려주지 않았습니다.": {
   "en": "Deployment management did not return a deployment id.",
   "es": "La gestión de despliegues no devolvió un id de despliegue.",
   "ja": "デプロイ管理がデプロイ id を返しませんでした。",
   "zh": "部署管理未返回部署 id。"
  },
  "배포 이미지를 알 수 없습니다.": {
   "en": "The deployment image is unknown.",
   "es": "Se desconoce la imagen del despliegue.",
   "ja": "デプロイイメージが不明です。",
   "zh": "未知的部署镜像。"
  },
  "배포 템플릿을 등록·수정·삭제할 수 있다.": {
   "en": "Can register, modify and delete deployment templates.",
   "es": "Permite registrar, modificar y eliminar plantillas de despliegue.",
   "ja": "デプロイテンプレートを登録・変更・削除できます。",
   "zh": "可以注册、修改和删除部署模板。"
  },
  "배포를 찾을 수 없습니다.": {
   "en": "The deployment could not be found.",
   "es": "No se encontró el despliegue.",
   "ja": "デプロイが見つかりません。",
   "zh": "找不到该部署。"
  },
  "배포할 빌드 이미지 버전이 없습니다. 빌드 이미지에서 버전을 골라 배포하세요.": {
   "en": "There is no build image version to deploy. Pick a version from the build images and deploy it.",
   "es": "No hay ninguna versión de imagen de compilación para desplegar. Elija una versión de las imágenes de compilación y despliéguela.",
   "ja": "デプロイするビルドイメージのバージョンがありません。ビルドイメージからバージョンを選んでデプロイしてください。",
   "zh": "没有可部署的构建镜像版本。请从构建镜像中选择一个版本进行部署。"
  },
  "버전 매니페스트가 잘려 합성사용자를 다 셀 수 없습니다 — 버전을 더 작게 찍으세요.": {
   "en": "The version manifest was truncated, so the synthetic users cannot all be counted — please take a smaller version snapshot.",
   "es": "El manifiesto de la versión se truncó y no se pueden contar todos los usuarios sintéticos: cree la versión con un tamaño menor.",
   "ja": "バージョンマニフェストが切り詰められ、合成ユーザーをすべて数えられません — バージョンをより小さく作成してください。",
   "zh": "版本清单被截断,无法统计全部合成用户 — 请创建更小的版本。"
  },
  "버전 태그는 영문·숫자·._- 50자 이하입니다.": {
   "en": "A version tag may contain letters, digits and ._- and be at most 50 characters.",
   "es": "La etiqueta de versión admite letras, números y ._-, con un máximo de 50 caracteres.",
   "ja": "バージョンタグは英数字と ._- で、50文字以下です。",
   "zh": "版本标签只能包含英文字母、数字及 ._-,且不超过 50 个字符。"
  },
  "버킷 이름이 필요합니다.": {
   "en": "A bucket name is required.",
   "es": "Se requiere el nombre del bucket.",
   "ja": "バケット名が必要です。",
   "zh": "需要存储桶名称。"
  },
  "버킷 접속 정보가 없습니다 — 데이터셋 수정에서 먼저 입력하세요.": {
   "en": "There is no bucket connection information — please enter it first in the dataset settings.",
   "es": "No hay información de conexión del bucket: introdúzcala primero al editar el conjunto de datos.",
   "ja": "バケットの接続情報がありません — 先にデータセットの編集で入力してください。",
   "zh": "没有存储桶连接信息 — 请先在编辑数据集时填写。"
  },
  "버킷과 객체 키가 필요합니다.": {
   "en": "A bucket and object key are required.",
   "es": "Se requieren el bucket y la clave del objeto.",
   "ja": "バケットとオブジェクトキーが必要です。",
   "zh": "需要存储桶和对象键。"
  },
  "벡터 저장소가 설정되지 않아 벡터 정보를 확인할 수 없습니다.": {
   "en": "The vector store is not configured, so vector information cannot be checked.",
   "es": "El almacén de vectores no está configurado, por lo que no se puede consultar la información de vectores.",
   "ja": "ベクトルストアが設定されていないため、ベクトル情報を確認できません。",
   "zh": "未配置向量存储,因此无法确认向量信息。"
  },
  "벤치마크 정의를 찾을 수 없습니다.": {
   "en": "The benchmark definition could not be found.",
   "es": "No se encontró la definición del benchmark.",
   "ja": "ベンチマーク定義が見つかりません。",
   "zh": "找不到基准测试定义。"
  },
  "벤치마크를 찾을 수 없습니다.": {
   "en": "The benchmark could not be found.",
   "es": "No se encontró el benchmark.",
   "ja": "ベンチマークが見つかりません。",
   "zh": "找不到该基准测试。"
  },
  "변경 사유(message)는 필수입니다.": {
   "en": "A change reason (message) is required.",
   "es": "El motivo del cambio (message) es obligatorio.",
   "ja": "変更理由(message)は必須です。",
   "zh": "变更原因(message)为必填项。"
  },
  "변환 SQL 은 SELECT 한 문장이어야 합니다.": {
   "en": "The conversion SQL must be a single SELECT statement.",
   "es": "El SQL de conversión debe ser una única sentencia SELECT.",
   "ja": "変換 SQL は SELECT 1文である必要があります。",
   "zh": "转换 SQL 必须是单条 SELECT 语句。"
  },
  "병합 메시지(title)는 필수입니다.": {
   "en": "A merge message (title) is required.",
   "es": "El mensaje de fusión (title) es obligatorio.",
   "ja": "マージメッセージ(title)は必須です。",
   "zh": "合并信息(title)为必填项。"
  },
  "보관된 항목은 적용할 수 없습니다.": {
   "en": "Archived items cannot be applied.",
   "es": "Los elementos archivados no se pueden aplicar.",
   "ja": "アーカイブされた項目は適用できません。",
   "zh": "已归档的项目无法应用。"
  },
  "보관할 자격 증명이 본문에 없습니다.": {
   "en": "The credentials to store are missing from the body.",
   "es": "Las credenciales que se van a guardar no están en el cuerpo de la solicitud.",
   "ja": "保管する認証情報が本文にありません。",
   "zh": "请求正文中没有要保存的凭据。"
  },
  "보기를 읽지 못함": {
   "en": "Failed to read the view",
   "es": "No se pudo leer la vista",
   "ja": "ビューの読み取りに失敗しました",
   "zh": "读取视图失败"
  },
  "보낸 차례가 너무 많이 쌓였습니다 — 실행기가 받기를 기다리세요.": {
   "en": "Too many turns have been queued — please wait for the runner to receive them.",
   "es": "Se han acumulado demasiados turnos enviados: espere a que el ejecutor los reciba.",
   "ja": "送信したターンが溜まりすぎています — 実行器が受け取るまでお待ちください。",
   "zh": "已发送的回合积压过多 — 请等待执行器接收。"
  },
  "보안 스캔이 이 환경에서는 꺼져 있습니다.": {
   "en": "Security scanning is turned off in this environment.",
   "es": "El análisis de seguridad está desactivado en este entorno.",
   "ja": "セキュリティスキャンはこの環境では無効になっています。",
   "zh": "安全扫描在此环境中已关闭。"
  },
  "보안 스캔이 진행 중입니다. 잠시 후 다시 시도하세요.": {
   "en": "A security scan is in progress. Please try again shortly.",
   "es": "Hay un análisis de seguridad en curso. Inténtelo de nuevo en unos instantes.",
   "ja": "セキュリティスキャンが進行中です。しばらくしてからもう一度お試しください。",
   "zh": "安全扫描正在进行中。请稍后重试。"
  },
  "보안 패치를 찾을 수 없습니다.": {
   "en": "The security patch could not be found.",
   "es": "No se encontró el parche de seguridad.",
   "ja": "セキュリティパッチが見つかりません。",
   "zh": "找不到该安全补丁。"
  },
  "본문 없는 응답": {
   "en": "Response with no body",
   "es": "Respuesta sin contenido",
   "ja": "本文のない応答",
   "zh": "没有正文的响应"
  },
  "본인이 만든 볼륨(또는 공유받은 볼륨)만 연결할 수 있습니다.": {
   "en": "You can only attach volumes you created (or volumes shared with you).",
   "es": "Solo puede conectar volúmenes que haya creado usted (o que se hayan compartido con usted).",
   "ja": "自分が作成したボリューム(または共有されたボリューム)のみ接続できます。",
   "zh": "只能挂载您自己创建的卷(或与您共享的卷)。"
  },
  "볼륨 생성 권한이 없는 네임스페이스는 기본값이 될 수 없습니다.": {
   "en": "A namespace without volume creation permission cannot be set as the default.",
   "es": "Un espacio de nombres sin permiso para crear volúmenes no puede ser el predeterminado.",
   "ja": "ボリューム作成権限のない名前空間はデフォルトに設定できません。",
   "zh": "没有创建卷权限的命名空间不能设为默认。"
  },
  "볼륨 연결을 해제하지 못했습니다.": {
   "en": "Failed to detach the volume.",
   "es": "No se pudo desconectar el volumen.",
   "ja": "ボリュームの接続を解除できませんでした。",
   "zh": "取消卷挂载失败。"
  },
  "볼륨 확인 실패": {
   "en": "Volume check failed",
   "es": "Error al comprobar el volumen",
   "ja": "ボリュームの確認に失敗しました",
   "zh": "卷检查失败"
  },
  "볼륨은 환경을 멈춘 뒤 바꿀 수 있습니다.": {
   "en": "Volumes can be changed after the environment is stopped.",
   "es": "Los volúmenes se pueden cambiar después de detener el entorno.",
   "ja": "ボリュームは環境を停止した後に変更できます。",
   "zh": "停止环境后才能更改卷。"
  },
  "볼륨을 연결하지 못했습니다(중복).": {
   "en": "Failed to attach the volume (duplicate).",
   "es": "No se pudo conectar el volumen (duplicado).",
   "ja": "ボリュームを接続できませんでした(重複)。",
   "zh": "挂载卷失败(重复)。"
  },
  "볼륨을 확인하지 못해 연결하지 않았습니다.": {
   "en": "The volume could not be verified, so it was not attached.",
   "es": "No se pudo verificar el volumen, por lo que no se conectó.",
   "ja": "ボリュームを確認できなかったため、接続しませんでした。",
   "zh": "无法确认卷,因此未挂载。"
  },
  "볼륨의 StorageClass 참조를 찾을 수 없습니다.": {
   "en": "The volume's StorageClass reference could not be found.",
   "es": "No se encontró la referencia de StorageClass del volumen.",
   "ja": "ボリュームの StorageClass 参照が見つかりません。",
   "zh": "找不到卷的 StorageClass 引用。"
  },
  "볼륨의 네임스페이스는 생성 후 바꿀 수 없습니다.": {
   "en": "A volume's namespace cannot be changed after creation.",
   "es": "El espacio de nombres de un volumen no se puede cambiar después de crearlo.",
   "ja": "ボリュームの名前空間は作成後に変更できません。",
   "zh": "卷的命名空间在创建后无法更改。"
  },
  "부모 메뉴 항목으로 자기 자신을 지정할 수 없습니다.": {
   "en": "A menu item cannot be set as its own parent.",
   "es": "Un elemento de menú no puede ser su propio elemento padre.",
   "ja": "メニュー項目を自分自身の親に指定することはできません。",
   "zh": "不能将菜单项指定为其自身的父项。"
  },
  "부모 메뉴 항목으로 자기 하위 항목을 지정할 수 없습니다.": {
   "en": "A menu item cannot be set as a child of itself as its parent.",
   "es": "Un elemento de menú no puede tener como padre a uno de sus propios elementos hijos.",
   "ja": "メニュー項目の下位項目を親に指定することはできません。",
   "zh": "不能将菜单项自己的子项指定为其父项。"
  },
  "브랜치나 저장소를 찾을 수 없습니다.": {
   "en": "The branch or repository could not be found.",
   "es": "No se encontró la rama o el repositorio.",
   "ja": "ブランチまたはリポジトリが見つかりません。",
   "zh": "找不到分支或仓库。"
  },
  "비밀번호가 너무 깁니다.": {
   "en": "The password is too long.",
   "es": "La contraseña es demasiado larga.",
   "ja": "パスワードが長すぎます。",
   "zh": "密码过长。"
  },
  "비밀번호가 올바르지 않습니다.": {
   "en": "The password is not correct.",
   "es": "La contraseña no es correcta.",
   "ja": "パスワードが正しくありません。",
   "zh": "密码不正确。"
  },
  "비밀번호가 필요합니다 — 수집 계정 비밀번호를 다시 입력하세요.": {
   "en": "A password is required — please re-enter the collection account password.",
   "es": "Se requiere la contraseña: vuelva a introducir la contraseña de la cuenta de recopilación.",
   "ja": "パスワードが必要です — 収集アカウントのパスワードを再入力してください。",
   "zh": "需要密码 — 请重新输入采集账户的密码。"
  },
  "비밀번호는 지금처럼 user-service 한 곳에만 있습니다. 통합 인증 화면은 인증 결과만 넘겨받습니다.": {
   "en": "Passwords remain in only one place, user-service, as before. The unified login screen only receives the authentication result.",
   "es": "Las contraseñas siguen estando en un único lugar, user-service, como hasta ahora. La pantalla de autenticación unificada solo recibe el resultado de la autenticación.",
   "ja": "パスワードはこれまでどおり user-service の一か所だけにあります。統合認証画面は認証結果だけを受け取ります。",
   "zh": "密码仍然只保存在 user-service 一处。统一认证界面只接收认证结果。"
  },
  "비용 관리에서 모든 프로젝트·사용자의 리소스·토큰 비용을 볼 수 있다(읽기만, 기본은 내 것과 내 프로젝트). 관리자는 비용 관리 > 사용자 탭에서 사용자별로 줄 수도 있다.": {
   "en": "In cost management, can view resource and token costs for all projects and users (read-only; by default only your own and your projects). Administrators can also grant this per user in Cost Management > Users tab.",
   "es": "En la gestión de costos, permite ver los costos de recursos y tokens de todos los proyectos y usuarios (solo lectura; por defecto solo los propios y los de sus proyectos). Los administradores también pueden concederlo por usuario en Gestión de costos > pestaña Usuarios.",
   "ja": "コスト管理で、すべてのプロジェクト・ユーザーのリソース・トークンコストを参照できます(読み取り専用。デフォルトでは自分と自分のプロジェクトのみ)。管理者は コスト管理 > ユーザー タブでユーザーごとに付与することもできます。",
   "zh": "在成本管理中可以查看所有项目和用户的资源与令牌成本(只读,默认仅限本人及本人所在项目)。管理员也可以在 成本管理 > 用户 选项卡中按用户授予。"
  },
  "빌드 로그를 찾을 수 없습니다.": {
   "en": "The build log could not be found.",
   "es": "No se encontró el registro de compilación.",
   "ja": "ビルドログが見つかりません。",
   "zh": "找不到构建日志。"
  },
  "사용 중인 키는 지울 수 없습니다 — 먼저 폐기하세요.": {
   "en": "A key in use cannot be deleted — revoke it first.",
   "es": "No se puede eliminar una clave en uso: revóquela primero.",
   "ja": "使用中のキーは削除できません — 先に失効させてください。",
   "zh": "正在使用的密钥无法删除 — 请先吊销。"
  },
  "사용자 API 키가 없습니다.": {
   "en": "There is no user API key.",
   "es": "No hay ninguna clave de API de usuario.",
   "ja": "ユーザーの API キーがありません。",
   "zh": "没有用户 API 密钥。"
  },
  "사용자 서비스에 연결할 수 없어 API 키를 검증하지 못했습니다.": {
   "en": "Could not connect to the user service, so the API key could not be verified.",
   "es": "No se pudo conectar con el servicio de usuarios, por lo que no se pudo verificar la clave de API.",
   "ja": "ユーザーサービスに接続できないため、API キーを検証できませんでした。",
   "zh": "无法连接用户服务,因此未能验证 API 密钥。"
  },
  "사용자 서비스에 연결할 수 없어 가입 신청을 처리하지 못했습니다.": {
   "en": "Could not connect to the user service, so the sign-up request could not be processed.",
   "es": "No se pudo conectar con el servicio de usuarios, por lo que no se pudo procesar la solicitud de registro.",
   "ja": "ユーザーサービスに接続できないため、登録申請を処理できませんでした。",
   "zh": "无法连接用户服务,因此未能处理注册申请。"
  },
  "사용자 서비스에 연결할 수 없어 대리 접속을 처리하지 못했습니다.": {
   "en": "Could not connect to the user service, so the impersonation could not be processed.",
   "es": "No se pudo conectar con el servicio de usuarios, por lo que no se pudo procesar el acceso delegado.",
   "ja": "ユーザーサービスに接続できないため、代理接続を処理できませんでした。",
   "zh": "无法连接用户服务,因此未能处理代理访问。"
  },
  "사용자 서비스에 연결할 수 없어 로그인을 처리하지 못했습니다.": {
   "en": "Could not connect to the user service, so the sign-in could not be processed.",
   "es": "No se pudo conectar con el servicio de usuarios, por lo que no se pudo procesar el inicio de sesión.",
   "ja": "ユーザーサービスに接続できないため、ログインを処理できませんでした。",
   "zh": "无法连接用户服务,因此未能处理登录。"
  },
  "사용자 서비스에 연결할 수 없어 세션을 조회하지 못했습니다.": {
   "en": "Could not connect to the user service, so the session could not be looked up.",
   "es": "No se pudo conectar con el servicio de usuarios, por lo que no se pudo consultar la sesión.",
   "ja": "ユーザーサービスに接続できないため、セッションを取得できませんでした。",
   "zh": "无法连接用户服务,因此未能查询会话。"
  },
  "사용자 이미지는 로그인한 사용자만 저장할 수 있습니다.": {
   "en": "User images can only be saved by signed-in users.",
   "es": "Las imágenes de usuario solo pueden ser guardadas por usuarios que hayan iniciado sesión.",
   "ja": "ユーザーイメージはログインしたユーザーのみ保存できます。",
   "zh": "用户镜像只有已登录的用户才能保存。"
  },
  "사용자 키로 바꾸려면 apiKey 가 필요합니다.": {
   "en": "apiKey is required to switch to a user key.",
   "es": "Se requiere apiKey para cambiar a una clave de usuario.",
   "ja": "ユーザーキーに切り替えるには apiKey が必要です。",
   "zh": "切换为用户密钥需要 apiKey。"
  },
  "사용자 토큰이 필요합니다.": {
   "en": "A user token is required.",
   "es": "Se requiere un token de usuario.",
   "ja": "ユーザートークンが必要です。",
   "zh": "需要用户令牌。"
  },
  "사용자를 등록·삭제하고 다른 사용자 정보·암호를 바꾸며, Role 배정(roleIds)과 가입 승인(status)을 바꿀 수 있다. 관리자 Role 배정·해제와 관리자 계정 변경·삭제는 관리자만 가능하다.": {
   "en": "Can register and delete users, change other users' information and passwords, and change Role assignments (roleIds) and sign-up approval (status). Assigning or removing the administrator Role and changing or deleting administrator accounts is limited to administrators.",
   "es": "Permite registrar y eliminar usuarios, cambiar la información y las contraseñas de otros usuarios, y modificar la asignación de Role (roleIds) y la aprobación de registro (status). Asignar o quitar el Role de administrador y modificar o eliminar cuentas de administrador solo está permitido a los administradores.",
   "ja": "ユーザーの登録・削除、他のユーザーの情報・パスワードの変更、Role の割り当て(roleIds)と登録承認(status)の変更ができます。管理者 Role の割り当て・解除と管理者アカウントの変更・削除は管理者のみ可能です。",
   "zh": "可以注册和删除用户,修改其他用户的信息和密码,并更改 Role 分配(roleIds)和注册审批(status)。分配或解除管理员 Role 以及修改、删除管理员账户仅限管理员。"
  },
  "사용자를 조회하지 못했습니다.": {
   "en": "Could not look up the user.",
   "es": "No se pudo consultar al usuario.",
   "ja": "ユーザーを取得できませんでした。",
   "zh": "未能查询用户。"
  },
  "삭제 사유(reason)가 필요합니다.": {
   "en": "A deletion reason (reason) is required.",
   "es": "Se requiere el motivo de eliminación (reason).",
   "ja": "削除理由(reason)が必要です。",
   "zh": "需要删除原因(reason)。"
  },
  "산출물을 찾을 수 없습니다.": {
   "en": "The artifact could not be found.",
   "es": "No se encontró el artefacto.",
   "ja": "成果物が見つかりません。",
   "zh": "找不到产出物。"
  },
  "상태는 draft/agreed": {
   "en": "Status is draft/agreed",
   "es": "El estado es draft/agreed",
   "ja": "状態は draft/agreed",
   "zh": "状态为 draft/agreed"
  },
  "새 프로젝트를 만들 수 있다(프로젝트 관리자 Role 보유자는 이 권한 없이도 가능).": {
   "en": "Can create new projects (holders of the project administrator Role can do so without this permission).",
   "es": "Permite crear nuevos proyectos (quienes tengan el Role de administrador de proyectos pueden hacerlo sin este permiso).",
   "ja": "新しいプロジェクトを作成できます(プロジェクト管理者 Role の保有者はこの権限がなくても可能です)。",
   "zh": "可以创建新项目(拥有项目管理员 Role 的用户无需此权限也可创建)。"
  },
  "샌드박스 상태를 갱신하지 못했습니다.": {
   "en": "Failed to update the sandbox status.",
   "es": "No se pudo actualizar el estado del entorno aislado.",
   "ja": "サンドボックスの状態を更新できませんでした。",
   "zh": "更新沙箱状态失败。"
  },
  "샌드박스 실행 런타임이 이 환경에서는 비활성화되어 있습니다.": {
   "en": "The sandbox execution runtime is disabled in this environment.",
   "es": "El runtime de ejecución del entorno aislado está deshabilitado en este entorno.",
   "ja": "サンドボックス実行ランタイムはこの環境では無効になっています。",
   "zh": "沙箱运行时在此环境中已被禁用。"
  },
  "샌드박스 실행을 시작하지 못했습니다.": {
   "en": "Failed to start the sandbox execution.",
   "es": "No se pudo iniciar la ejecución del entorno aislado.",
   "ja": "サンドボックスの実行を開始できませんでした。",
   "zh": "启动沙箱运行失败。"
  },
  "샌드박스 종료를 기록하지 못했습니다.": {
   "en": "Failed to record the sandbox termination.",
   "es": "No se pudo registrar la finalización del entorno aislado.",
   "ja": "サンドボックスの終了を記録できませんでした。",
   "zh": "记录沙箱结束失败。"
  },
  "샌드박스를 삭제하지 못했습니다.": {
   "en": "Failed to delete the sandbox.",
   "es": "No se pudo eliminar el entorno aislado.",
   "ja": "サンドボックスを削除できませんでした。",
   "zh": "删除沙箱失败。"
  },
  "생성 중에는 지울 수 없습니다.": {
   "en": "It cannot be deleted while being created.",
   "es": "No se puede eliminar mientras se está creando.",
   "ja": "作成中は削除できません。",
   "zh": "创建过程中无法删除。"
  },
  "서명이 만료됐습니다 — 잡을 다시 제출하세요.": {
   "en": "The signature has expired — please resubmit the job.",
   "es": "La firma ha caducado: vuelva a enviar el trabajo.",
   "ja": "署名の有効期限が切れました — ジョブを再送信してください。",
   "zh": "签名已过期 — 请重新提交作业。"
  },
  "서명이 올바르지 않습니다.": {
   "en": "The signature is not valid.",
   "es": "La firma no es válida.",
   "ja": "署名が正しくありません。",
   "zh": "签名无效。"
  },
  "서버 인증 설정이 올바르지 않습니다.": {
   "en": "The server authentication settings are not valid.",
   "es": "La configuración de autenticación del servidor no es válida.",
   "ja": "サーバー認証の設定が正しくありません。",
   "zh": "服务器认证设置不正确。"
  },
  "서브모듈 안의 파일은 여기서 고칠 수 없습니다 — 그 소스의 저장소에서 고칩니다.": {
   "en": "Files inside a submodule cannot be edited here — edit them in that source's repository.",
   "es": "Los archivos dentro de un submódulo no se pueden editar aquí: edítelos en el repositorio de ese origen.",
   "ja": "サブモジュール内のファイルはここでは変更できません — そのソースのリポジトリで変更してください。",
   "zh": "子模块内的文件无法在此处修改 — 请在其源仓库中修改。"
  },
  "서브모듈 커밋을 찾지 못했습니다.": {
   "en": "The submodule commit could not be found.",
   "es": "No se encontró el commit del submódulo.",
   "ja": "サブモジュールのコミットが見つかりません。",
   "zh": "找不到子模块的提交。"
  },
  "서비스 간 전용 엔드포인트입니다(서비스 토큰 또는 관리자).": {
   "en": "This is an endpoint for service-to-service use only (service token or administrator).",
   "es": "Este endpoint es solo para comunicación entre servicios (token de servicio o administrador).",
   "ja": "サービス間専用のエンドポイントです(サービストークンまたは管理者)。",
   "zh": "此端点仅供服务间调用(服务令牌或管理员)。"
  },
  "서비스 간 전용 엔드포인트입니다.": {
   "en": "This is an endpoint for service-to-service use only.",
   "es": "Este endpoint es solo para comunicación entre servicios.",
   "ja": "サービス間専用のエンドポイントです。",
   "zh": "此端点仅供服务间调用。"
  },
  "서비스 간 호출 전용 경로입니다(서비스 토큰 필요).": {
   "en": "This path is for service-to-service calls only (a service token is required).",
   "es": "Esta ruta es solo para llamadas entre servicios (se requiere un token de servicio).",
   "ja": "サービス間呼び出し専用のパスです(サービストークンが必要です)。",
   "zh": "此路径仅供服务间调用(需要服务令牌)。"
  },
  "서비스 주소가 설정되지 않았습니다.": {
   "en": "The service address is not set.",
   "es": "No se ha configurado la dirección del servicio.",
   "ja": "サービスアドレスが設定されていません。",
   "zh": "未设置服务地址。"
  },
  "서비스 토큰 또는 관리자만 부를 수 있는 내부 경로입니다.": {
   "en": "This is an internal path that can only be called with a service token or by an administrator.",
   "es": "Es una ruta interna que solo puede llamarse con un token de servicio o por un administrador.",
   "ja": "サービストークンまたは管理者のみが呼び出せる内部パスです。",
   "zh": "这是仅限服务令牌或管理员调用的内部路径。"
  },
  "서비스 토큰이나 관리자만 호출할 수 있습니다.": {
   "en": "It can only be called with a service token or by an administrator.",
   "es": "Solo puede llamarse con un token de servicio o por un administrador.",
   "ja": "サービストークンまたは管理者のみが呼び出せます。",
   "zh": "只能使用服务令牌或由管理员调用。"
  },
  "서빙 pod 가 준비되지 않았습니다(pod 로그를 확인하세요).": {
   "en": "The serving pod is not ready (check the pod logs).",
   "es": "El pod del servicio no está listo (compruebe los registros del pod).",
   "ja": "サービング Pod の準備ができていません(Pod ログを確認してください)。",
   "zh": "服务 Pod 尚未就绪(请查看 Pod 日志)。"
  },
  "서빙 게이트는 관리자만 설정합니다.": {
   "en": "Only administrators can configure the serving gate.",
   "es": "Solo los administradores pueden configurar la puerta de servicio.",
   "ja": "サービングゲートは管理者のみが設定できます。",
   "zh": "服务网关只有管理员才能设置。"
  },
  "서빙 런타임이 구성되지 않았습니다.": {
   "en": "The serving runtime is not configured.",
   "es": "El runtime de servicio no está configurado.",
   "ja": "サービングランタイムが構成されていません。",
   "zh": "未配置服务运行时。"
  },
  "서빙에 등록된 모델이 없습니다.": {
   "en": "There is no model registered in the serving.",
   "es": "No hay ningún modelo registrado en el servicio.",
   "ja": "サービングに登録されたモデルがありません。",
   "zh": "服务中没有已注册的模型。"
  },
  "서빙에 등록된 모델이 없어 실행할 수 없습니다.": {
   "en": "There is no model registered in the serving, so it cannot be run.",
   "es": "No hay ningún modelo registrado en el servicio, por lo que no se puede ejecutar.",
   "ja": "サービングに登録されたモデルがないため、実行できません。",
   "zh": "服务中没有已注册的模型,因此无法运行。"
  },
  "서빙이 실행 중이 아니라 embed 를 호출할 수 없습니다.": {
   "en": "The serving is not running, so embed cannot be called.",
   "es": "El serving no está en ejecución, por lo que no se puede llamar a embed.",
   "ja": "サービングが実行中でないため、embed を呼び出せません。",
   "zh": "服务未在运行,无法调用 embed。"
  },
  "서빙이 실행 중이 아니라 rerank 를 호출할 수 없습니다.": {
   "en": "The serving is not running, so rerank cannot be called.",
   "es": "El servicio no está en ejecución, por lo que no se puede llamar a rerank.",
   "ja": "サービングが実行中ではないため、rerank を呼び出せません。",
   "zh": "服务未在运行,因此无法调用 rerank。"
  },
  "서빙이 올바른 embeddings 배열을 주지 않았습니다.": {
   "en": "The serving did not return a valid embeddings array.",
   "es": "El serving no devolvió una matriz de embeddings válida.",
   "ja": "サービングが正しい embeddings 配列を返しませんでした。",
   "zh": "服务未返回有效的 embeddings 数组。"
  },
  "서빙이 올바른 scores 배열을 주지 않았습니다.": {
   "en": "The serving did not return a valid scores array.",
   "es": "El servicio no devolvió una matriz scores válida.",
   "ja": "サービングが正しい scores 配列を返しませんでした。",
   "zh": "服务未返回有效的 scores 数组。"
  },
  "설정 AGENT_SOURCE_READ_TOKEN 이 없어 팩 빌드가 Code Assistant 소스(서브모듈)를 받지 못합니다.": {
   "en": "Setting AGENT_SOURCE_READ_TOKEN is missing, so the pack build cannot fetch the Code Assistant source (submodule).",
   "es": "Falta la configuración AGENT_SOURCE_READ_TOKEN, por lo que la compilación del paquete no puede obtener el código fuente de Code Assistant (submódulo).",
   "ja": "設定 AGENT_SOURCE_READ_TOKEN がないため、パックのビルドが Code Assistant のソース(サブモジュール)を取得できません。",
   "zh": "缺少设置 AGENT_SOURCE_READ_TOKEN，包构建无法获取 Code Assistant 源码(子模块)。"
  },
  "설정 DevEnvCI(Harbor 로봇)가 없어 빌드가 이미지를 올리지 못합니다.": {
   "en": "Setting DevEnvCI (Harbor robot) is missing, so the build cannot push images.",
   "es": "Falta la configuración DevEnvCI (robot de Harbor), por lo que la compilación no puede subir imágenes.",
   "ja": "設定 DevEnvCI(Harbor ロボット)がないため、ビルドがイメージをプッシュできません。",
   "zh": "缺少设置 DevEnvCI(Harbor 机器人)，构建无法推送镜像。"
  },
  "설정 관리(ExternalAiServices)를 조회할 수 없습니다.": {
   "en": "Settings management (ExternalAiServices) cannot be looked up.",
   "es": "No se puede consultar la gestión de configuración (ExternalAiServices).",
   "ja": "設定管理(ExternalAiServices)を取得できません。",
   "zh": "无法查询设置管理(ExternalAiServices)。"
  },
  "설정 관리(ExternalAiServices)를 조회할 수 없어 외부 모델을 등록할 수 없습니다.": {
   "en": "Settings management (ExternalAiServices) cannot be looked up, so the external model cannot be registered.",
   "es": "No se puede consultar la gestión de configuración (ExternalAiServices), por lo que no se puede registrar el modelo externo.",
   "ja": "設定管理(ExternalAiServices)を取得できないため、外部モデルを登録できません。",
   "zh": "无法查询设置管理(ExternalAiServices),因此无法注册外部模型。"
  },
  "설정 관리의 시스템 제공 키(ExternalAiSystemKeys)를 읽을 수 없습니다 — 잠시 뒤 다시 시도하거나 사용자 키를 입력하세요.": {
   "en": "The system-provided keys (ExternalAiSystemKeys) in settings management cannot be read — please try again shortly or enter a user key.",
   "es": "No se pueden leer las claves proporcionadas por el sistema (ExternalAiSystemKeys) de la gestión de configuración: inténtelo de nuevo en unos instantes o introduzca una clave de usuario.",
   "ja": "設定管理のシステム提供キー(ExternalAiSystemKeys)を読み取れません — しばらくしてからもう一度試すか、ユーザーキーを入力してください。",
   "zh": "无法读取设置管理中的系统提供密钥(ExternalAiSystemKeys) — 请稍后重试或输入用户密钥。"
  },
  "성공한 작업만 게시할 수 있습니다.": {
   "en": "Only successful jobs can be published.",
   "es": "Solo se pueden publicar los trabajos que hayan finalizado correctamente.",
   "ja": "成功したジョブのみ公開できます。",
   "zh": "只有成功的作业才能发布。"
  },
  "성공해 이미지가 있는 빌드만 점검할 수 있습니다.": {
   "en": "Only successful builds that have an image can be inspected.",
   "es": "Solo se pueden inspeccionar las compilaciones correctas que tengan imagen.",
   "ja": "成功してイメージがあるビルドのみ点検できます。",
   "zh": "只有成功且带有镜像的构建才能检查。"
  },
  "세션 서명이 올바르지 않습니다.": {
   "en": "The session signature is not valid.",
   "es": "La firma de la sesión no es válida.",
   "ja": "セッションの署名が正しくありません。",
   "zh": "会话签名无效。"
  },
  "세션 토큰 형식이 올바르지 않습니다.": {
   "en": "The session token format is not valid.",
   "es": "El formato del token de sesión no es válido.",
   "ja": "セッショントークンの形式が正しくありません。",
   "zh": "会话令牌格式无效。"
  },
  "세션에 해당하는 사용자를 찾을 수 없습니다.": {
   "en": "The user for the session could not be found.",
   "es": "No se encontró al usuario de la sesión.",
   "ja": "セッションに対応するユーザーが見つかりません。",
   "zh": "找不到该会话对应的用户。"
  },
  "세션을 연 사람만 차례를 보낼 수 있습니다.": {
   "en": "Only the person who opened the session can send turns.",
   "es": "Solo quien abrió la sesión puede enviar turnos.",
   "ja": "セッションを開いた人のみがターンを送信できます。",
   "zh": "只有打开会话的人才能发送回合。"
  },
  "세션을 조회하지 못했습니다.": {
   "en": "Could not look up the session.",
   "es": "No se pudo consultar la sesión.",
   "ja": "セッションを取得できませんでした。",
   "zh": "未能查询会话。"
  },
  "세션이 만료되었습니다. 다시 접속해 주세요.": {
   "en": "The session has expired. Please connect again.",
   "es": "La sesión ha caducado. Vuelva a conectarse.",
   "ja": "セッションの有効期限が切れました。再度接続してください。",
   "zh": "会话已过期。请重新连接。"
  },
  "세션이 올바르지 않습니다. 다시 로그인해 주세요.": {
   "en": "The session is not valid. Please sign in again.",
   "es": "La sesión no es válida. Inicie sesión de nuevo.",
   "ja": "セッションが正しくありません。再度ログインしてください。",
   "zh": "会话无效。请重新登录。"
  },
  "세션이 필요합니다.": {
   "en": "A session is required.",
   "es": "Se requiere una sesión.",
   "ja": "セッションが必要です。",
   "zh": "需要会话。"
  },
  "소스 스토리지가 구성되지 않았습니다.": {
   "en": "The source storage is not configured.",
   "es": "El almacenamiento de origen no está configurado.",
   "ja": "ソースストレージが構成されていません。",
   "zh": "未配置源存储。"
  },
  "소스 저장소가 연결되지 않았습니다.": {
   "en": "The source repository is not connected.",
   "es": "El repositorio de origen no está conectado.",
   "ja": "ソースリポジトリが接続されていません。",
   "zh": "未连接源仓库。"
  },
  "소유자·멤버가 아니어도 모든 개발 프로젝트를 관리할 수 있다 — 설정 변경·삭제·멤버 초대·알림 규칙, 개발 동작(워크스페이스·빌드·PR 작성/코멘트·dev 배포·이미지 스캔), 관리 동작(승격·되돌리기·환경 설정·stage/prod 배포·환경 변수·볼륨·파이프라인·PR 병합·사용자 템플릿).": {
   "en": "Can manage all development projects even if not an owner or member — changing settings, deleting, inviting members, notification rules; development actions (workspaces, builds, creating/commenting on PRs, dev deployment, image scanning); and management actions (promotion, rollback, environment settings, stage/prod deployment, environment variables, volumes, pipelines, PR merging, user templates).",
   "es": "Permite gestionar todos los proyectos de desarrollo aunque no sea propietario ni miembro: cambiar la configuración, eliminar, invitar miembros, reglas de notificación; acciones de desarrollo (espacios de trabajo, compilaciones, crear/comentar PR, despliegue dev, análisis de imágenes) y acciones de gestión (promoción, reversión, configuración de entornos, despliegue stage/prod, variables de entorno, volúmenes, pipelines, fusión de PR, plantillas de usuario).",
   "ja": "所有者・メンバーでなくても、すべての開発プロジェクトを管理できます — 設定の変更・削除、メンバーの招待、通知ルール、開発操作(ワークスペース・ビルド・PR の作成/コメント・dev デプロイ・イメージスキャン)、管理操作(昇格・ロールバック・環境設定・stage/prod デプロイ・環境変数・ボリューム・パイプライン・PR マージ・ユーザーテンプレート)。",
   "zh": "即使不是所有者或成员,也可以管理所有开发项目 — 设置变更、删除、邀请成员、通知规则,开发操作(工作区、构建、创建/评论 PR、dev 部署、镜像扫描),以及管理操作(晋升、回滚、环境设置、stage/prod 部署、环境变量、卷、流水线、合并 PR、用户模板)。"
  },
  "소유자가 아닌 데이터셋의 접근 정책·객체를 변경하고 입력 항목을 삭제·반영할 수 있다.": {
   "en": "Can change the access policy and objects of datasets you do not own, and delete or apply input items.",
   "es": "Permite modificar la política de acceso y los objetos de conjuntos de datos que no son de su propiedad, y eliminar o aplicar elementos de entrada.",
   "ja": "所有者ではないデータセットのアクセスポリシー・オブジェクトを変更し、入力項目を削除・反映できます。",
   "zh": "可以修改非自己所有的数据集的访问策略和对象,并删除、应用输入项。"
  },
  "소유자가 아닌 배포도 수정·삭제·동기화·롤백·매니페스트/토폴로지 변경할 수 있다.": {
   "en": "Can also modify, delete, sync, roll back and change the manifest/topology of deployments you do not own.",
   "es": "Permite también modificar, eliminar, sincronizar, revertir y cambiar el manifiesto/topología de despliegues que no son de su propiedad.",
   "ja": "所有者ではないデプロイも変更・削除・同期・ロールバック・マニフェスト/トポロジの変更ができます。",
   "zh": "可以修改、删除、同步、回滚非自己所有的部署,并更改其清单/拓扑。"
  },
  "수정할 필드가 없습니다.": {
   "en": "There are no fields to modify.",
   "es": "No hay campos que modificar.",
   "ja": "変更するフィールドがありません。",
   "zh": "没有需要修改的字段。"
  },
  "수집 설정이 없습니다 — 먼저 수집 설정을 저장하세요.": {
   "en": "There is no collection setting — please save the collection settings first.",
   "es": "No hay configuración de recopilación: guarde primero la configuración de recopilación.",
   "ja": "収集設定がありません — 先に収集設定を保存してください。",
   "zh": "没有采集设置 — 请先保存采集设置。"
  },
  "스캔을 요청할 권한이 없습니다 — DevEnvCI 의 Harbor 계정에 scan 권한이 필요합니다.": {
   "en": "You do not have permission to request a scan — the Harbor account in DevEnvCI needs the scan permission.",
   "es": "No tiene permiso para solicitar un análisis: la cuenta de Harbor de DevEnvCI necesita el permiso scan.",
   "ja": "スキャンをリクエストする権限がありません — DevEnvCI の Harbor アカウントに scan 権限が必要です。",
   "zh": "没有请求扫描的权限 — DevEnvCI 的 Harbor 账户需要 scan 权限。"
  },
  "스캔이 이미 진행 중입니다.": {
   "en": "A scan is already in progress.",
   "es": "Ya hay un análisis en curso.",
   "ja": "スキャンはすでに進行中です。",
   "zh": "扫描已在进行中。"
  },
  "스케줄 실행은 스케줄러만 요청할 수 있습니다.": {
   "en": "Scheduled runs can only be requested by the scheduler.",
   "es": "Las ejecuciones programadas solo puede solicitarlas el planificador.",
   "ja": "スケジュール実行はスケジューラーのみがリクエストできます。",
   "zh": "计划执行只能由调度器请求。"
  },
  "스케줄은 cron 5필드 형식이어야 합니다(예: 0 2 * * *).": {
   "en": "The schedule must be in cron 5-field format (e.g. 0 2 * * *).",
   "es": "La programación debe tener el formato cron de 5 campos (p. ej., 0 2 * * *).",
   "ja": "スケジュールは cron の5フィールド形式である必要があります(例: 0 2 * * *)。",
   "zh": "计划必须采用 cron 5 字段格式(例如 0 2 * * *)。"
  },
  "스크립트를 등록하지 못했습니다(중복된 식별자).": {
   "en": "Failed to register the script (duplicate identifier).",
   "es": "No se pudo registrar el script (identificador duplicado).",
   "ja": "スクリプトを登録できませんでした(識別子の重複)。",
   "zh": "注册脚本失败(标识符重复)。"
  },
  "스키마 문서는 JSON 객체여야 합니다.": {
   "en": "The schema document must be a JSON object.",
   "es": "El documento de esquema debe ser un objeto JSON.",
   "ja": "スキーマドキュメントは JSON オブジェクトである必要があります。",
   "zh": "模式文档必须是 JSON 对象。"
  },
  "스키마 문서의 중첩이 너무 깊어 해석할 수 없습니다.": {
   "en": "The schema document is nested too deeply to be interpreted.",
   "es": "El documento de esquema tiene un anidamiento demasiado profundo para interpretarse.",
   "ja": "スキーマドキュメントのネストが深すぎて解釈できません。",
   "zh": "模式文档嵌套过深,无法解析。"
  },
  "스키마에 호출 주소(servers)가 없습니다.": {
   "en": "The schema has no call address (servers).",
   "es": "El esquema no tiene dirección de llamada (servers).",
   "ja": "スキーマに呼び出しアドレス(servers)がありません。",
   "zh": "模式中没有调用地址(servers)。"
  },
  "승인 대상 도구 이름은 비어 있지 않은 문자열(100자 이하)이어야 합니다.": {
   "en": "The tool name requiring approval must be a non-empty string (100 characters or fewer).",
   "es": "El nombre de la herramienta sujeta a aprobación debe ser una cadena no vacía (máximo 100 caracteres).",
   "ja": "承認対象のツール名は空でない文字列(100文字以下)である必要があります。",
   "zh": "需审批的工具名称必须是非空字符串(不超过 100 个字符)。"
  },
  "시뮬레이션이 꺼진 노드입니다. 먼저 켜 주세요.": {
   "en": "Simulation is turned off on this node. Please turn it on first.",
   "es": "La simulación está desactivada en este nodo. Actívela primero.",
   "ja": "シミュレーションがオフになっているノードです。先にオンにしてください。",
   "zh": "该节点已关闭模拟。请先开启。"
  },
  "시뮬레이터 런타임 인증에 실패했습니다.": {
   "en": "Simulator runtime authentication failed.",
   "es": "Falló la autenticación del runtime del simulador.",
   "ja": "シミュレーターランタイムの認証に失敗しました。",
   "zh": "模拟器运行时认证失败。"
  },
  "시뮬레이터 합성사용자 — simulator-service 합성 배치가 만든다": {
   "en": "Simulator synthetic user — created by a simulator-service synthetic batch",
   "es": "Usuario sintético del simulador: lo crea un lote sintético de simulator-service",
   "ja": "シミュレーター合成ユーザー — simulator-service の合成バッチが作成します",
   "zh": "模拟器合成用户 — 由 simulator-service 的合成批处理创建"
  },
  "시뮬레이터 환경을 찾을 수 없습니다.": {
   "en": "The simulator environment could not be found.",
   "es": "No se encontró el entorno del simulador.",
   "ja": "シミュレーター環境が見つかりません。",
   "zh": "找不到模拟器环境。"
  },
  "시설물을 찾을 수 없습니다.": {
   "en": "The facility could not be found.",
   "es": "No se encontró la instalación.",
   "ja": "施設が見つかりません。",
   "zh": "找不到该设施。"
  },
  "시스템 이미지는 관리자만 등록할 수 있습니다.": {
   "en": "System images can only be registered by administrators.",
   "es": "Las imágenes del sistema solo pueden ser registradas por administradores.",
   "ja": "システムイメージは管理者のみが登録できます。",
   "zh": "系统镜像只有管理员才能注册。"
  },
  "시스템 이미지는 관리자만 바꿀 수 있습니다.": {
   "en": "System images can only be changed by administrators.",
   "es": "Las imágenes del sistema solo pueden ser modificadas por administradores.",
   "ja": "システムイメージは管理者のみが変更できます。",
   "zh": "系统镜像只有管理员才能修改。"
  },
  "시스템 이미지는 관리자만 지정할 수 있습니다.": {
   "en": "System images can only be specified by administrators.",
   "es": "Las imágenes del sistema solo pueden ser especificadas por administradores.",
   "ja": "システムイメージは管理者のみが指定できます。",
   "zh": "系统镜像只有管理员才能指定。"
  },
  "시스템 제공 키를 쓰면 apiKey 를 보내지 않습니다.": {
   "en": "Do not send apiKey when using a system-provided key.",
   "es": "No envíe apiKey cuando use una clave proporcionada por el sistema.",
   "ja": "システム提供キーを使う場合は apiKey を送信しません。",
   "zh": "使用系统提供的密钥时不要发送 apiKey。"
  },
  "시작용 Dockerfile 추가": {
   "en": "Add a starter Dockerfile",
   "es": "Añadir un Dockerfile inicial",
   "ja": "スターター用 Dockerfile を追加",
   "zh": "添加入门用 Dockerfile"
  },
  "시크릿 드리프트 스캔을 수동 실행하고 스캔 상태를 조회할 수 있다.": {
   "en": "Can manually run the secret drift scan and view the scan status.",
   "es": "Permite ejecutar manualmente el análisis de deriva de secretos y consultar su estado.",
   "ja": "シークレットドリフトスキャンを手動実行し、スキャン状態を参照できます。",
   "zh": "可以手动运行密钥漂移扫描并查看扫描状态。"
  },
  "시크릿 마스크 값은 저장할 수 없습니다.": {
   "en": "A masked secret value cannot be saved.",
   "es": "No se puede guardar un valor de secreto enmascarado.",
   "ja": "シークレットのマスク値は保存できません。",
   "zh": "无法保存密钥的掩码值。"
  },
  "시크릿 키가 필요합니다 — 오브젝트 스토리지 시크릿 키를 다시 입력하세요.": {
   "en": "A secret key is required — please re-enter the object storage secret key.",
   "es": "Se requiere la clave secreta: vuelva a introducir la clave secreta del almacenamiento de objetos.",
   "ja": "シークレットキーが必要です — オブジェクトストレージのシークレットキーを再入力してください。",
   "zh": "需要密钥 — 请重新输入对象存储的密钥。"
  },
  "시크릿 항목의 값을 일괄 변경할 수 있다(연동 계정 비밀번호 동기화 포함).": {
   "en": "Can bulk-change the values of secret items (including syncing linked account passwords).",
   "es": "Permite cambiar en bloque los valores de los elementos secretos (incluida la sincronización de contraseñas de cuentas vinculadas).",
   "ja": "シークレット項目の値を一括変更できます(連携アカウントのパスワード同期を含む)。",
   "zh": "可以批量修改密钥项的值(包括同步关联账户的密码)。"
  },
  "시험할 아이디와 비밀번호를 입력하세요.": {
   "en": "Enter the ID and password to test.",
   "es": "Introduzca el ID y la contraseña que desea probar.",
   "ja": "テストするIDとパスワードを入力してください。",
   "zh": "请输入要测试的账号和密码。"
  },
  "신청서 저장 호출 실패": {
   "en": "Failed to call application saving",
   "es": "Error al llamar al guardado de la solicitud",
   "ja": "申請書の保存呼び出しに失敗しました",
   "zh": "调用保存申请表失败"
  },
  "실제 학습 잡으로 실행하려면 학습 스크립트(scriptId)를 지정해야 합니다.": {
   "en": "To run as a real training job, you must specify a training script (scriptId).",
   "es": "Para ejecutarlo como un trabajo de entrenamiento real, debe especificar un script de entrenamiento (scriptId).",
   "ja": "実際の学習ジョブとして実行するには、学習スクリプト(scriptId)を指定する必要があります。",
   "zh": "要作为真实训练作业运行,必须指定训练脚本(scriptId)。"
  },
  "실측 피험자 한 명의 기록 — 체격·보행 계측·원천 파일(c3d/trc/mot) 위치와 계측 조건. 파일은 데이터셋 버킷에 올린 뒤 경로를 적습니다.": {
   "en": "Record of one measured subject — body size, gait measurements, location of source files (c3d/trc/mot) and measurement conditions. Upload the files to the dataset bucket, then enter the paths.",
   "es": "Registro de un sujeto medido: complexión, mediciones de la marcha, ubicación de los archivos de origen (c3d/trc/mot) y condiciones de medición. Suba los archivos al bucket del conjunto de datos y luego indique las rutas.",
   "ja": "実測被験者一人の記録 — 体格・歩行計測・元ファイル(c3d/trc/mot)の場所と計測条件。ファイルはデータセットのバケットにアップロードしてからパスを記入します。",
   "zh": "一名实测受试者的记录 — 体格、步态测量、源文件(c3d/trc/mot)位置及测量条件。请先将文件上传到数据集存储桶，再填写路径。"
  },
  "실행 Job 을 만들 수 없습니다 — 클러스터 안이 아니거나 AGENT_RUNTIME_NAMESPACE 가 없습니다.": {
   "en": "Cannot create the run Job — not running inside a cluster, or AGENT_RUNTIME_NAMESPACE is not set.",
   "es": "No se puede crear el Job de ejecución: no se está dentro de un clúster o falta AGENT_RUNTIME_NAMESPACE.",
   "ja": "実行 Job を作成できません — クラスター内ではないか、AGENT_RUNTIME_NAMESPACE がありません。",
   "zh": "无法创建运行 Job — 不在集群内,或未设置 AGENT_RUNTIME_NAMESPACE。"
  },
  "실행 Pod 가 유실되었습니다 — 재실행해 주세요.": {
   "en": "The execution Pod was lost — please run it again.",
   "es": "Se perdió el Pod de ejecución: vuelva a ejecutarlo.",
   "ja": "実行 Pod が失われました — 再実行してください。",
   "zh": "执行 Pod 已丢失 — 请重新运行。"
  },
  "실행 결과를 기록하지 못했습니다.": {
   "en": "Failed to record the execution result.",
   "es": "No se pudo registrar el resultado de la ejecución.",
   "ja": "実行結果を記録できませんでした。",
   "zh": "记录执行结果失败。"
  },
  "실행 런타임이 꺼져 있어 이미지를 저장할 수 없습니다.": {
   "en": "The execution runtime is turned off, so the image cannot be saved.",
   "es": "El runtime de ejecución está desactivado, por lo que no se puede guardar la imagen.",
   "ja": "実行ランタイムが無効のため、イメージを保存できません。",
   "zh": "执行运行时已关闭,因此无法保存镜像。"
  },
  "실행 런타임이 꺼져 있어 템플릿을 업데이트할 수 없습니다.": {
   "en": "The execution runtime is turned off, so the template cannot be updated.",
   "es": "El runtime de ejecución está desactivado, por lo que no se puede actualizar la plantilla.",
   "ja": "実行ランタイムが無効のため、テンプレートを更新できません。",
   "zh": "执行运行时已关闭,因此无法更新模板。"
  },
  "실행 런타임이 꺼져 있어 템플릿을 저장할 수 없습니다.": {
   "en": "The execution runtime is turned off, so the template cannot be saved.",
   "es": "El runtime de ejecución está desactivado, por lo que no se puede guardar la plantilla.",
   "ja": "実行ランタイムが無効のため、テンプレートを保存できません。",
   "zh": "执行运行时已关闭,因此无法保存模板。"
  },
  "실행 위임 토큰을 발급하지 못했습니다(auth-service 를 확인하세요).": {
   "en": "Failed to issue the execution delegation token (check auth-service).",
   "es": "No se pudo emitir el token de delegación de ejecución (compruebe auth-service).",
   "ja": "実行委任トークンを発行できませんでした(auth-service を確認してください)。",
   "zh": "签发执行委托令牌失败(请检查 auth-service)。"
  },
  "실행 이력을 찾을 수 없습니다.": {
   "en": "The execution history could not be found.",
   "es": "No se encontró el historial de ejecución.",
   "ja": "実行履歴が見つかりません。",
   "zh": "找不到执行历史。"
  },
  "실행 이미지 단계에서 그 패키지만 배포판 저장소의 최신으로 올립니다 — 빌드할 때 패키지 저장소에 닿아야 합니다. 베이스 이미지가 root 가 아닌 사용자로 실행되면 그 블록만 root 로 돌리고 원래 사용자로 되돌립니다. 근본 해결은 베이스 이미지를 새 판으로 올리는 것입니다.": {
   "en": "In the runtime image stage, only those packages are upgraded to the latest from the distribution repository — the package repository must be reachable at build time. If the base image runs as a non-root user, only that block runs as root and then switches back to the original user. The real fix is to upgrade the base image to a new version.",
   "es": "En la etapa de la imagen de ejecución solo se actualizan esos paquetes a la última versión del repositorio de la distribución; el repositorio de paquetes debe ser accesible durante la compilación. Si la imagen base se ejecuta con un usuario distinto de root, solo ese bloque se ejecuta como root y luego se vuelve al usuario original. La solución de fondo es actualizar la imagen base a una nueva versión.",
   "ja": "実行イメージの段階で、そのパッケージだけをディストリビューションのリポジトリの最新に上げます — ビルド時にパッケージリポジトリへ到達できる必要があります。ベースイメージが root 以外のユーザーで実行される場合、そのブロックだけ root で実行し元のユーザーに戻します。根本的な解決はベースイメージを新しい版に上げることです。",
   "zh": "在运行镜像阶段，仅将这些软件包升级到发行版仓库中的最新版本 — 构建时必须能访问软件包仓库。如果基础镜像以非 root 用户运行，则仅该代码块以 root 运行，随后切回原用户。根本解决办法是将基础镜像升级到新版本。"
  },
  "실행 이미지가 지정되지 않았습니다.": {
   "en": "No execution image is specified.",
   "es": "No se ha especificado la imagen de ejecución.",
   "ja": "実行イメージが指定されていません。",
   "zh": "未指定执行镜像。"
  },
  "실행 중(running)인 서빙에서만 롤아웃할 수 있습니다.": {
   "en": "A rollout can only be done on a serving that is running.",
   "es": "El despliegue progresivo solo puede hacerse en un servicio en ejecución (running).",
   "ja": "ロールアウトは実行中(running)のサービングでのみ行えます。",
   "zh": "只能在运行中(running)的服务上进行发布。"
  },
  "실행 중(running)인 서빙에서만 배치 추론을 돌릴 수 있습니다.": {
   "en": "Batch inference can only be run on a serving that is running.",
   "es": "La inferencia por lotes solo puede ejecutarse en un servicio en ejecución (running).",
   "ja": "バッチ推論は実行中(running)のサービングでのみ実行できます。",
   "zh": "只能在运行中(running)的服务上运行批量推理。"
  },
  "실행 중(running)인 서빙에서만 호출할 수 있습니다.": {
   "en": "It can only be called on a serving that is running.",
   "es": "Solo puede llamarse en un servicio en ejecución (running).",
   "ja": "実行中(running)のサービングでのみ呼び出せます。",
   "zh": "只能在运行中(running)的服务上调用。"
  },
  "실행 중단을 기록하지 못했습니다.": {
   "en": "Failed to record the execution stop.",
   "es": "No se pudo registrar la detención de la ejecución.",
   "ja": "実行の中断を記録できませんでした。",
   "zh": "记录执行中止失败。"
  },
  "실행 중에는 지울 수 없습니다.": {
   "en": "It cannot be deleted while running.",
   "es": "No se puede eliminar mientras está en ejecución.",
   "ja": "実行中は削除できません。",
   "zh": "运行期间无法删除。"
  },
  "실행 중인 Pod 에만 터미널을 열 수 있습니다.": {
   "en": "A terminal can only be opened on a running Pod.",
   "es": "Solo se puede abrir un terminal en un Pod en ejecución.",
   "ja": "ターミナルは実行中の Pod でのみ開けます。",
   "zh": "只能在运行中的 Pod 上打开终端。"
  },
  "실행 중인 샌드박스의 볼륨은 바꿀 수 없습니다. 실행이 끝난 뒤 바꾸세요.": {
   "en": "The volumes of a running sandbox cannot be changed. Change them after the execution finishes.",
   "es": "No se pueden cambiar los volúmenes de un entorno aislado en ejecución. Cámbielos cuando termine la ejecución.",
   "ja": "実行中のサンドボックスのボリュームは変更できません。実行が終わってから変更してください。",
   "zh": "运行中沙箱的卷无法更改。请在运行结束后再更改。"
  },
  "실행 중인 서비스가 없습니다.": {
   "en": "There are no running services.",
   "es": "No hay servicios en ejecución.",
   "ja": "実行中のサービスがありません。",
   "zh": "没有正在运行的服务。"
  },
  "실행 중인 워크스페이스가 없습니다. 워크스페이스를 먼저 생성해 주세요.": {
   "en": "There is no running workspace. Please create a workspace first.",
   "es": "No hay ningún espacio de trabajo en ejecución. Cree primero un espacio de trabajo.",
   "ja": "実行中のワークスペースがありません。先にワークスペースを作成してください。",
   "zh": "没有正在运行的工作区。请先创建工作区。"
  },
  "실행 중인 워크스페이스만 템플릿으로 저장할 수 있습니다.": {
   "en": "Only a running workspace can be saved as a template.",
   "es": "Solo un espacio de trabajo en ejecución puede guardarse como plantilla.",
   "ja": "実行中のワークスペースのみテンプレートとして保存できます。",
   "zh": "只有运行中的工作区才能保存为模板。"
  },
  "실행 중인 작업 공간만 이미지로 저장할 수 있습니다.": {
   "en": "Only a running workspace can be saved as an image.",
   "es": "Solo un espacio de trabajo en ejecución puede guardarse como imagen.",
   "ja": "実行中のワークスペースのみイメージとして保存できます。",
   "zh": "只有运行中的工作区才能保存为镜像。"
  },
  "실행 중인 처리 요청은 지울 수 없습니다.": {
   "en": "A processing request that is running cannot be deleted.",
   "es": "No se puede eliminar una solicitud de procesamiento en ejecución.",
   "ja": "実行中の処理リクエストは削除できません。",
   "zh": "正在运行的处理请求无法删除。"
  },
  "실행 중인 평가는 삭제할 수 없습니다.": {
   "en": "An evaluation that is running cannot be deleted.",
   "es": "No se puede eliminar una evaluación en ejecución.",
   "ja": "実行中の評価は削除できません。",
   "zh": "正在运行的评估无法删除。"
  },
  "실행 중인 환경만 멈출 수 있습니다.": {
   "en": "Only a running environment can be stopped.",
   "es": "Solo se puede detener un entorno en ejecución.",
   "ja": "実行中の環境のみ停止できます。",
   "zh": "只有运行中的环境才能停止。"
  },
  "실행 파일 저장소(RUN_FILES_*)가 설정되지 않아 파일 파라미터를 받을 수 없습니다.": {
   "en": "The run file storage (RUN_FILES_*) is not configured, so file parameters cannot be accepted.",
   "es": "El almacenamiento de archivos de ejecución (RUN_FILES_*) no está configurado, por lo que no se pueden aceptar parámetros de archivo.",
   "ja": "実行ファイルストレージ(RUN_FILES_*)が設定されていないため、ファイルパラメーターを受け取れません。",
   "zh": "未配置运行文件存储(RUN_FILES_*),因此无法接收文件参数。"
  },
  "실행 파일 저장소가 설정되지 않았습니다.": {
   "en": "The run file storage is not configured.",
   "es": "El almacenamiento de archivos de ejecución no está configurado.",
   "ja": "実行ファイルストレージが設定されていません。",
   "zh": "未配置运行文件存储。"
  },
  "실행한 사람·관리자만 지울 수 있습니다.": {
   "en": "Only the person who ran it or an administrator can delete it.",
   "es": "Solo quien lo ejecutó o un administrador puede eliminarlo.",
   "ja": "実行した人または管理者のみが削除できます。",
   "zh": "只有执行者或管理员才能删除。"
  },
  "실험을 찾을 수 없습니다.": {
   "en": "The experiment could not be found.",
   "es": "No se encontró el experimento.",
   "ja": "実験が見つかりません。",
   "zh": "找不到该实验。"
  },
  "아이디 또는 비밀번호가 올바르지 않습니다.": {
   "en": "The ID or password is not correct.",
   "es": "El ID o la contraseña no son correctos.",
   "ja": "IDまたはパスワードが正しくありません。",
   "zh": "账号或密码不正确。"
  },
  "아이콘 이미지가 비어 있습니다.": {
   "en": "The icon image is empty.",
   "es": "La imagen del icono está vacía.",
   "ja": "アイコン画像が空です。",
   "zh": "图标图片为空。"
  },
  "아이콘 이미지가 없습니다.": {
   "en": "There is no icon image.",
   "es": "No hay imagen del icono.",
   "ja": "アイコン画像がありません。",
   "zh": "没有图标图片。"
  },
  "아직 머티리얼라이즈되지 않았습니다.": {
   "en": "It has not been materialized yet.",
   "es": "Aún no se ha materializado.",
   "ja": "まだマテリアライズされていません。",
   "zh": "尚未物化。"
  },
  "알림 규칙이 없습니다.": {
   "en": "There are no notification rules.",
   "es": "No hay reglas de notificación.",
   "ja": "通知ルールがありません。",
   "zh": "没有通知规则。"
  },
  "알림 발행이 설정되지 않아 메일을 보낼 수 없습니다.": {
   "en": "Notification publishing is not configured, so the email cannot be sent.",
   "es": "La publicación de notificaciones no está configurada, por lo que no se puede enviar el correo.",
   "ja": "通知の発行が設定されていないため、メールを送信できません。",
   "zh": "未配置通知发布,因此无法发送邮件。"
  },
  "알림 웹훅 토큰이 맞지 않습니다.": {
   "en": "The notification webhook token does not match.",
   "es": "El token del webhook de notificaciones no coincide.",
   "ja": "通知 Webhook のトークンが一致しません。",
   "zh": "通知 Webhook 令牌不匹配。"
  },
  "알림을 켜려면 수신자(alertRecipientIds)가 1명 이상 필요합니다.": {
   "en": "To turn on notifications, at least one recipient (alertRecipientIds) is required.",
   "es": "Para activar las notificaciones se necesita al menos un destinatario (alertRecipientIds).",
   "ja": "通知を有効にするには、受信者(alertRecipientIds)が1名以上必要です。",
   "zh": "要开启通知,至少需要 1 名接收人(alertRecipientIds)。"
  },
  "암호화 마스터키가 주입되지 않았습니다.": {
   "en": "The encryption master key has not been injected.",
   "es": "No se ha inyectado la clave maestra de cifrado.",
   "ja": "暗号化マスターキーが注入されていません。",
   "zh": "未注入加密主密钥。"
  },
  "액세스 키와 시크릿 키가 필요합니다.": {
   "en": "An access key and a secret key are required.",
   "es": "Se requieren una clave de acceso y una clave secreta.",
   "ja": "アクセスキーとシークレットキーが必要です。",
   "zh": "需要访问密钥和私有密钥。"
  },
  "양식 입력값 응답에 id 가 없습니다.": {
   "en": "The form input value response has no id.",
   "es": "La respuesta del valor de entrada del formulario no contiene id.",
   "ja": "フォーム入力値のレスポンスに id がありません。",
   "zh": "表单输入值的响应中没有 id。"
  },
  "업로드된 파일이 비어 있습니다.": {
   "en": "The uploaded file is empty.",
   "es": "El archivo subido está vacío.",
   "ja": "アップロードされたファイルが空です。",
   "zh": "上传的文件为空。"
  },
  "에이전트 id 형식이 올바르지 않습니다.": {
   "en": "The agent id format is not valid.",
   "es": "El formato del id del agente no es válido.",
   "ja": "エージェント id の形式が正しくありません。",
   "zh": "智能体 id 格式不正确。"
  },
  "에이전트 key 는 영문 소문자 · 숫자 · . _ - 63자까지입니다.": {
   "en": "An agent key may contain lowercase letters, digits and . _ - up to 63 characters.",
   "es": "La key del agente admite letras minúsculas, números y . _ - con un máximo de 63 caracteres.",
   "ja": "エージェント key は英小文字・数字・. _ - で、63文字までです。",
   "zh": "智能体 key 只能包含小写英文字母、数字及 . _ -,最长 63 个字符。"
  },
  "에이전트 관리 권한을 확인하지 못했습니다.": {
   "en": "Could not verify agent management permission.",
   "es": "No se pudo verificar el permiso de gestión de agentes.",
   "ja": "エージェント管理権限を確認できませんでした。",
   "zh": "未能确认智能体管理权限。"
  },
  "에이전트 도구용 MCP 서버(Streamable HTTP, /mcp)를 Python 으로 만드는 템플릿입니다. 배포한 뒤 도구 관리에서 MCP 서버로 가져와 에이전트에 연결합니다.": {
   "en": "A template for building an MCP server (Streamable HTTP, /mcp) for agent tools in Python. After deploying it, import it as an MCP server in tool management and connect it to an agent.",
   "es": "Plantilla para crear en Python un servidor MCP (Streamable HTTP, /mcp) para herramientas de agentes. Tras desplegarlo, impórtelo como servidor MCP en la gestión de herramientas y conéctelo a un agente.",
   "ja": "エージェントツール用の MCP サーバー(Streamable HTTP、/mcp)を Python で作成するテンプレートです。デプロイした後、ツール管理で MCP サーバーとして取り込み、エージェントに接続します。",
   "zh": "用 Python 构建智能体工具所用 MCP 服务器(Streamable HTTP,/mcp)的模板。部署后,在工具管理中将其导入为 MCP 服务器并连接到智能体。"
  },
  "에이전트 런타임 응답이 중간에 끊겼습니다.": {
   "en": "The agent runtime response was cut off midway.",
   "es": "La respuesta del runtime del agente se interrumpió a mitad de camino.",
   "ja": "エージェントランタイムのレスポンスが途中で切断されました。",
   "zh": "智能体运行时的响应在中途中断。"
  },
  "에이전트 런타임을 다시 시작하는 중입니다. 잠시 후 다시 시도하세요.": {
   "en": "The agent runtime is restarting. Please try again shortly.",
   "es": "El runtime del agente se está reiniciando. Inténtelo de nuevo en unos instantes.",
   "ja": "エージェントランタイムを再起動しています。しばらくしてからもう一度お試しください。",
   "zh": "智能体运行时正在重新启动。请稍后重试。"
  },
  "에이전트 목록의 source 가 올바르지 않습니다.": {
   "en": "The source of the agent list is not valid.",
   "es": "El source de la lista de agentes no es válido.",
   "ja": "エージェント一覧の source が正しくありません。",
   "zh": "智能体列表的 source 无效。"
  },
  "에이전트 목록의 각 항목은 객체여야 합니다.": {
   "en": "Each item in the agent list must be an object.",
   "es": "Cada elemento de la lista de agentes debe ser un objeto.",
   "ja": "エージェント一覧の各項目はオブジェクトである必要があります。",
   "zh": "智能体列表中的每一项都必须是对象。"
  },
  "에이전트 서비스만 부를 수 있습니다.": {
   "en": "It can only be called by the agent service.",
   "es": "Solo puede ser llamado por el servicio de agentes.",
   "ja": "エージェントサービスのみが呼び出せます。",
   "zh": "只能由智能体服务调用。"
  },
  "에이전트 서비스에 연결할 수 없어 관리 권한을 확인하지 못했습니다.": {
   "en": "Could not connect to the agent service, so management permission could not be verified.",
   "es": "No se pudo conectar con el servicio de agentes, por lo que no se pudo verificar el permiso de gestión.",
   "ja": "エージェントサービスに接続できないため、管理権限を確認できませんでした。",
   "zh": "无法连接智能体服务,因此未能确认管理权限。"
  },
  "에이전트 실행 코드(LangGraph/LangChain 런타임)를 직접 고치는 템플릿입니다. 플랫폼 기본 런타임 소스로 시작하고, 개발환경에 'Agent Runtime' 태그를 달면 에이전트 생성 화면에서 이 프로젝트로 에이전트를 만들 수 있습니다.": {
   "en": "A template for directly modifying the agent execution code (LangGraph/LangChain runtime). It starts from the platform's default runtime source, and if you attach the 'Agent Runtime' tag to a dev environment, you can create an agent from this project on the agent creation screen.",
   "es": "Plantilla para modificar directamente el código de ejecución del agente (runtime LangGraph/LangChain). Parte del código fuente del runtime predeterminado de la plataforma y, si añade la etiqueta 'Agent Runtime' a un entorno de desarrollo, podrá crear un agente a partir de este proyecto en la pantalla de creación de agentes.",
   "ja": "エージェントの実行コード(LangGraph/LangChain ランタイム)を直接修正するテンプレートです。プラットフォーム標準のランタイムソースから始まり、開発環境に 'Agent Runtime' タグを付けると、エージェント作成画面でこのプロジェクトからエージェントを作成できます。",
   "zh": "用于直接修改智能体执行代码(LangGraph/LangChain 运行时)的模板。它以平台默认运行时源码为起点,给开发环境添加 'Agent Runtime' 标签后,即可在创建智能体页面中基于此项目创建智能体。"
  },
  "에이전트가 삭제되었습니다.": {
   "en": "The agent has been deleted.",
   "es": "El agente ha sido eliminado.",
   "ja": "エージェントが削除されました。",
   "zh": "智能体已被删除。"
  },
  "에이전트에 연결된 모델서빙이 없습니다(servingId).": {
   "en": "The agent has no connected model serving (servingId).",
   "es": "El agente no tiene ningún servicio de modelos conectado (servingId).",
   "ja": "エージェントに接続されたモデルサービングがありません(servingId)。",
   "zh": "智能体没有关联的模型服务(servingId)。"
  },
  "에이전트에 연결된 모델서빙이 없습니다.": {
   "en": "The agent has no connected model serving.",
   "es": "El agente no tiene ningún servicio de modelos conectado.",
   "ja": "エージェントに接続されたモデルサービングがありません。",
   "zh": "智能体没有关联的模型服务。"
  },
  "엑셀에서 내보낸 CSV(여러 레코드)를 데이터 규격 JSON 과 함께 올립니다. 규격은 열 이름·타입·단위·설명을 적은 목록이고 CSV 헤더와 맞아야 저장됩니다. 적용하면 CSV 본문과 규격이 데이터셋 오브젝트로 쓰입니다.": {
   "en": "Upload a CSV exported from Excel (multiple records) together with a data spec JSON. The spec is a list of column names, types, units and descriptions, and must match the CSV header to be saved. When applied, the CSV body and the spec are written as dataset objects.",
   "es": "Suba un CSV exportado desde Excel (varios registros) junto con un JSON de especificación de datos. La especificación es una lista de nombres de columna, tipos, unidades y descripciones, y debe coincidir con la cabecera del CSV para guardarse. Al aplicarlo, el cuerpo del CSV y la especificación se escriben como objetos del conjunto de datos.",
   "ja": "Excel から書き出した CSV(複数レコード)をデータ仕様 JSON と一緒にアップロードします。仕様は列名・型・単位・説明を記したリストで、CSV ヘッダーと一致しないと保存されません。適用すると CSV 本文と仕様がデータセットオブジェクトとして書き込まれます。",
   "zh": "将从 Excel 导出的 CSV(多条记录)与数据规范 JSON 一起上传。规范是列名、类型、单位和说明的列表，必须与 CSV 表头一致才能保存。应用后，CSV 正文和规范将写入为数据集对象。"
  },
  "엔드포인트는 http(s):// 로 시작해야 합니다.": {
   "en": "The endpoint must start with http(s)://.",
   "es": "El endpoint debe empezar por http(s)://.",
   "ja": "エンドポイントは http(s):// で始まる必要があります。",
   "zh": "端点必须以 http(s):// 开头。"
  },
  "엔티티를 고르면 조인 키 확인과 피처 추론을 함께 합니다.": {
   "en": "Selecting an entity checks the join key and infers features at the same time.",
   "es": "Al seleccionar una entidad se comprueba la clave de unión y se infieren las características a la vez.",
   "ja": "エンティティを選ぶと、結合キーの確認とフィーチャーの推論を同時に行います。",
   "zh": "选择实体后，将同时检查连接键并推断特征。"
  },
  "엔티티를 찾을 수 없습니다.": {
   "en": "Entity not found.",
   "es": "No se encontró la entidad.",
   "ja": "エンティティが見つかりません。",
   "zh": "找不到实体。"
  },
  "연결 주소를 받지 못했습니다.": {
   "en": "The connection address was not received.",
   "es": "No se recibió la dirección de conexión.",
   "ja": "接続先アドレスを受け取れませんでした。",
   "zh": "未收到连接地址。"
  },
  "연결된 모델서빙이 없습니다.": {
   "en": "There is no connected model serving.",
   "es": "No hay ningún serving de modelo conectado.",
   "ja": "接続されているモデルサービングがありません。",
   "zh": "没有已连接的模型服务。"
  },
  "연결된 포트가 아닙니다.": {
   "en": "This port is not connected.",
   "es": "Este puerto no está conectado.",
   "ja": "接続されていないポートです。",
   "zh": "该端口未连接。"
  },
  "연결한 볼륨의 PVC 를 찾지 못했습니다(볼륨이 아직 만들어지지 않았거나 지워졌습니다): ": {
   "en": "Could not find the PVC of the attached volume (the volume has not been created yet or has been deleted): ",
   "es": "No se encontró el PVC del volumen conectado (el volumen aún no se ha creado o fue eliminado): ",
   "ja": "接続したボリュームのPVCが見つかりません(ボリュームがまだ作成されていないか、削除されました): ",
   "zh": "找不到已连接卷的 PVC(该卷尚未创建或已被删除): "
  },
  "연결한 볼륨의 PVC 를 찾지 못했습니다: ": {
   "en": "Could not find the PVC of the attached volume: ",
   "es": "No se encontró el PVC del volumen conectado: ",
   "ja": "接続したボリュームのPVCが見つかりません: ",
   "zh": "找不到已连接卷的 PVC: "
  },
  "연결할 수 있는 회원이 아닙니다.": {
   "en": "This member cannot be connected.",
   "es": "Este miembro no se puede conectar.",
   "ja": "接続できるメンバーではありません。",
   "zh": "该成员无法连接。"
  },
  "열린 패치 PR 이 아닙니다.": {
   "en": "This is not an open patch PR.",
   "es": "No es un PR de parche abierto.",
   "ja": "オープン中のパッチPRではありません。",
   "zh": "这不是处于打开状态的补丁 PR。"
  },
  "예산을 찾을 수 없습니다.": {
   "en": "Budget not found.",
   "es": "No se encontró el presupuesto.",
   "ja": "予算が見つかりません。",
   "zh": "找不到预算。"
  },
  "오브젝트 스토리지 데이터셋 파일만 가져올 수 있습니다.": {
   "en": "Only object storage dataset files can be imported.",
   "es": "Solo se pueden importar archivos de conjuntos de datos de almacenamiento de objetos.",
   "ja": "オブジェクトストレージのデータセットファイルのみ取り込めます。",
   "zh": "只能导入对象存储数据集文件。"
  },
  "오브젝트 스토리지 데이터셋에만 게시할 수 있습니다.": {
   "en": "Publishing is only available for object storage datasets.",
   "es": "Solo se puede publicar en conjuntos de datos de almacenamiento de objetos.",
   "ja": "オブジェクトストレージのデータセットにのみ公開できます。",
   "zh": "只能发布到对象存储数据集。"
  },
  "오브젝트 스토리지 데이터셋은 원본을 직접 조회하므로 수집 설정을 쓰지 않습니다.": {
   "en": "Object storage datasets query the source directly, so ingestion settings are not used.",
   "es": "Los conjuntos de datos de almacenamiento de objetos consultan el origen directamente, por lo que no se usa la configuración de ingesta.",
   "ja": "オブジェクトストレージのデータセットは原本を直接参照するため、収集設定は使用しません。",
   "zh": "对象存储数据集直接查询原始数据,因此不使用采集设置。"
  },
  "오브젝트 스토리지 유형 데이터셋에서만 사용할 수 있습니다.": {
   "en": "Only available for object storage type datasets.",
   "es": "Solo está disponible para conjuntos de datos de tipo almacenamiento de objetos.",
   "ja": "オブジェクトストレージ型のデータセットでのみ使用できます。",
   "zh": "仅可用于对象存储类型的数据集。"
  },
  "온라인 저장소(REDIS_HOST)가 설정되지 않았습니다.": {
   "en": "The online store (REDIS_HOST) is not configured.",
   "es": "El almacén en línea (REDIS_HOST) no está configurado.",
   "ja": "オンラインストア(REDIS_HOST)が設定されていません。",
   "zh": "未配置在线存储(REDIS_HOST)。"
  },
  "온라인 저장소(Redis)가 설정되지 않았습니다.": {
   "en": "The online store (Redis) is not configured.",
   "es": "El almacén en línea (Redis) no está configurado.",
   "ja": "オンラインストア(Redis)が設定されていません。",
   "zh": "未配置在线存储(Redis)。"
  },
  "온라인 저장소에 이 엔티티의 피처가 없습니다.": {
   "en": "The online store has no features for this entity.",
   "es": "El almacén en línea no tiene características para esta entidad.",
   "ja": "オンラインストアにこのエンティティのフィーチャーがありません。",
   "zh": "在线存储中没有该实体的特征。"
  },
  "온클라우드 AI 플랫폼 에이전트 소스 저장소 (자동 생성)": {
   "en": "온클라우드 AI platform agent source repository (auto-generated)",
   "es": "Repositorio de código fuente de agentes de la plataforma 온클라우드 AI (generado automáticamente)",
   "ja": "온클라우드 AI プラットフォーム エージェントソースリポジトリ(自動生成)",
   "zh": "온클라우드 AI 平台智能体源代码仓库(自动生成)"
  },
  "온톨로지 문서·개념 검색, 그래프 탐색, 질의응답을 쓸 수 있다.": {
   "en": "Can use ontology document and concept search, graph exploration and question answering.",
   "es": "Puede usar la búsqueda de documentos y conceptos de la ontología, la exploración de grafos y las preguntas y respuestas.",
   "ja": "オントロジーのドキュメント・概念検索、グラフ探索、質疑応答を利用できる。",
   "zh": "可以使用本体文档与概念搜索、图谱探索和问答。"
  },
  "온톨로지 빌더의 관리 기능(사용자·그룹·역할·API 키·LLM 제공자·프롬프트·설정)과 시스템 연동 API(디렉터리 동기화·LLM 전환·지식 연계·도구 등록)를 쓸 수 있다.": {
   "en": "Can use the Ontology Builder's administration features (users, groups, roles, API keys, LLM providers, prompts, settings) and system integration APIs (directory sync, LLM switching, knowledge linking, tool registration).",
   "es": "Puede usar las funciones de administración del Ontology Builder (usuarios, grupos, roles, claves de API, proveedores de LLM, prompts, configuración) y las API de integración del sistema (sincronización de directorio, cambio de LLM, vinculación de conocimiento, registro de herramientas).",
   "ja": "オントロジービルダーの管理機能(ユーザー・グループ・ロール・API キー・LLM プロバイダー・プロンプト・設定)とシステム連携 API(ディレクトリ同期・LLM 切り替え・ナレッジ連携・ツール登録)を利用できる。",
   "zh": "可以使用本体构建器的管理功能(用户、组、角色、API 密钥、LLM 提供方、提示词、设置)和系统集成 API(目录同步、LLM 切换、知识关联、工具注册)。"
  },
  "온톨로지 프로젝트를 만들고 설정·멤버를 바꾸며 개념·계층·관계·공리를 직접 고칠 수 있다.": {
   "en": "Can create ontology projects, change their settings and members, and directly edit concepts, hierarchies, relations and axioms.",
   "es": "Puede crear proyectos de ontología, cambiar su configuración y miembros, y editar directamente conceptos, jerarquías, relaciones y axiomas.",
   "ja": "オントロジープロジェクトを作成し、設定・メンバーを変更し、概念・階層・関係・公理を直接編集できる。",
   "zh": "可以创建本体项目、更改设置和成员,并直接修改概念、层级、关系和公理。"
  },
  "온톨로지 프로젝트에 문서를 올리고 다시 파싱하거나 지울 수 있다.": {
   "en": "Can upload documents to an ontology project and re-parse or delete them.",
   "es": "Puede subir documentos a un proyecto de ontología y volver a analizarlos o eliminarlos.",
   "ja": "オントロジープロジェクトにドキュメントをアップロードし、再パースまたは削除できる。",
   "zh": "可以向本体项目上传文档,并重新解析或删除。"
  },
  "온톨로지 프로젝트의 문서·개념·계층·관계·공리·버전을 조회하고 내려받을 수 있다.": {
   "en": "Can view and download the documents, concepts, hierarchies, relations, axioms and versions of an ontology project.",
   "es": "Puede consultar y descargar los documentos, conceptos, jerarquías, relaciones, axiomas y versiones de un proyecto de ontología.",
   "ja": "オントロジープロジェクトのドキュメント・概念・階層・関係・公理・バージョンを閲覧・ダウンロードできる。",
   "zh": "可以查看和下载本体项目的文档、概念、层级、关系、公理和版本。"
  },
  "올바른 파일 경로가 아닙니다.": {
   "en": "This is not a valid file path.",
   "es": "No es una ruta de archivo válida.",
   "ja": "正しいファイルパスではありません。",
   "zh": "文件路径无效。"
  },
  "외부 AI 서비스는 등록 후 바꿀 수 없습니다 — 다른 서비스가 필요하면 새 서빙을 등록하세요.": {
   "en": "An external AI service cannot be changed after registration. If you need a different service, register a new serving.",
   "es": "Un servicio de IA externo no se puede cambiar después de registrarlo. Si necesita otro servicio, registre un nuevo serving.",
   "ja": "外部AIサービスは登録後に変更できません。別のサービスが必要な場合は、新しいサービングを登録してください。",
   "zh": "外部 AI 服务注册后无法更改。如需其他服务,请注册新的服务。"
  },
  "외부 IdP(구글·네이버·카카오·OIDC)를 조회·등록·수정·삭제할 수 있다.": {
   "en": "Can view, register, edit and delete external IdPs (Google, Naver, Kakao, OIDC).",
   "es": "Puede consultar, registrar, modificar y eliminar IdP externos (Google, Naver, Kakao, OIDC).",
   "ja": "外部IdP(Google・Naver・Kakao・OIDC)を参照・登録・編集・削除できます。",
   "zh": "可以查看、注册、修改和删除外部 IdP(Google、Naver、Kakao、OIDC)。"
  },
  "외부 모델 등록에는 external 객체가 필요합니다.": {
   "en": "Registering an external model requires an external object.",
   "es": "El registro de un modelo externo requiere un objeto external.",
   "ja": "外部モデルの登録にはexternalオブジェクトが必要です。",
   "zh": "注册外部模型需要 external 对象。"
  },
  "외부 서빙 롤아웃은 externalModel(대상 모델 이름)이 필요합니다.": {
   "en": "An external serving rollout requires externalModel (the target model name).",
   "es": "El despliegue progresivo de un serving externo requiere externalModel (el nombre del modelo de destino).",
   "ja": "外部サービングのロールアウトにはexternalModel(対象モデル名)が必要です。",
   "zh": "外部服务的滚动发布需要 externalModel(目标模型名称)。"
  },
  "외부 서빙에는 외부 라우팅을 둘 수 없습니다.": {
   "en": "External routing cannot be set on an external serving.",
   "es": "No se puede configurar el enrutamiento externo en un serving externo.",
   "ja": "外部サービングには外部ルーティングを設定できません。",
   "zh": "外部服务不能设置外部路由。"
  },
  "외부 에이전트는 런타임 프로젝트를 고를 수 없습니다.": {
   "en": "An external agent cannot select a runtime project.",
   "es": "Un agente externo no puede seleccionar un proyecto de runtime.",
   "ja": "外部エージェントはランタイムプロジェクトを選択できません。",
   "zh": "外部智能体不能选择运行时项目。"
  },
  "외부 에이전트는 이 플랫폼이 짓지 않아 자동 빌드 & 배포를 켤 수 없습니다.": {
   "en": "This platform does not build external agents, so automatic build & deploy cannot be enabled.",
   "es": "Esta plataforma no compila los agentes externos, por lo que no se puede activar la compilación y el despliegue automáticos.",
   "ja": "外部エージェントはこのプラットフォームでビルドしないため、自動ビルド&デプロイを有効にできません。",
   "zh": "外部智能体不由本平台构建,因此无法启用自动构建和部署。"
  },
  "외부 인증 URL 은 http(s):// 로 시작하는 주소여야 합니다.": {
   "en": "The external authentication URL must start with http(s)://.",
   "es": "La URL de autenticación externa debe comenzar con http(s)://.",
   "ja": "外部認証URLはhttp(s)://で始まるアドレスである必要があります。",
   "zh": "外部认证 URL 必须以 http(s):// 开头。"
  },
  "외부 인증 URL 을 입력하세요.": {
   "en": "Enter the external authentication URL.",
   "es": "Introduzca la URL de autenticación externa.",
   "ja": "外部認証URLを入力してください。",
   "zh": "请输入外部认证 URL。"
  },
  "외부 저장소를 쓰는 개발환경은 템플릿 저장소를 만들 수 없습니다.": {
   "en": "A development environment that uses an external repository cannot create a template repository.",
   "es": "Un entorno de desarrollo que usa un repositorio externo no puede crear un repositorio de plantillas.",
   "ja": "外部リポジトリを使用する開発環境ではテンプレートリポジトリを作成できません。",
   "zh": "使用外部仓库的开发环境无法创建模板仓库。"
  },
  "외부 접속은 플랫폼 클러스터에 배포할 때만 쓸 수 있습니다 — 다른 클러스터의 Service 는 플랫폼 게이트웨이(Kong)에서 닿지 않습니다.": {
   "en": "External access is only available when deploying to the platform cluster. Services in other clusters cannot be reached from the platform gateway (Kong).",
   "es": "El acceso externo solo se puede usar al desplegar en el clúster de la plataforma. Los Service de otros clústeres no son accesibles desde la puerta de enlace de la plataforma (Kong).",
   "ja": "外部アクセスはプラットフォームクラスターにデプロイする場合にのみ使用できます。他のクラスターのServiceにはプラットフォームゲートウェイ(Kong)から到達できません。",
   "zh": "外部访问仅在部署到平台集群时可用。平台网关(Kong)无法访问其他集群的 Service。"
  },
  "외부 접속을 켜려면 형상에 Service 가 있어야 합니다 — Kong 이 보낼 곳이 없습니다.": {
   "en": "To enable external access, the configuration must contain a Service. Kong would have nowhere to send traffic.",
   "es": "Para activar el acceso externo, la configuración debe incluir un Service. Kong no tendría adónde enviar el tráfico.",
   "ja": "外部アクセスを有効にするには、構成にServiceが必要です。Kongの転送先がありません。",
   "zh": "要启用外部访问,配置中必须包含 Service。否则 Kong 没有可转发的目标。"
  },
  "외부로 보내려면 대체 외부 서빙(fallbackServingId)을 지정하세요.": {
   "en": "To send externally, specify a fallback external serving (fallbackServingId).",
   "es": "Para enviar al exterior, especifique un serving externo alternativo (fallbackServingId).",
   "ja": "外部へ送信するには、代替の外部サービング(fallbackServingId)を指定してください。",
   "zh": "要转发到外部,请指定备用外部服务(fallbackServingId)。"
  },
  "요청 본문은 JSON 객체여야 합니다.": {
   "en": "The request body must be a JSON object.",
   "es": "El cuerpo de la solicitud debe ser un objeto JSON.",
   "ja": "リクエスト本文はJSONオブジェクトである必要があります。",
   "zh": "请求体必须是 JSON 对象。"
  },
  "요청 본문이 JSON 객체가 아닙니다.": {
   "en": "The request body is not a JSON object.",
   "es": "El cuerpo de la solicitud no es un objeto JSON.",
   "ja": "リクエスト本文がJSONオブジェクトではありません。",
   "zh": "请求体不是 JSON 对象。"
  },
  "요청이 데이터 제약을 위반했습니다.": {
   "en": "The request violated a data constraint.",
   "es": "La solicitud infringe una restricción de datos.",
   "ja": "リクエストがデータ制約に違反しています。",
   "zh": "请求违反了数据约束。"
  },
  "워크스페이스 런타임이 꺼져 있습니다.": {
   "en": "The workspace runtime is turned off.",
   "es": "El runtime del espacio de trabajo está desactivado.",
   "ja": "ワークスペースランタイムが無効になっています。",
   "zh": "工作区运行时已关闭。"
  },
  "워크스페이스 실행 런타임이 이 환경에서는 비활성화되어 있습니다.": {
   "en": "The workspace execution runtime is disabled in this environment.",
   "es": "El runtime de ejecución del espacio de trabajo está desactivado en este entorno.",
   "ja": "ワークスペース実行ランタイムはこの環境では無効になっています。",
   "zh": "此环境已禁用工作区执行运行时。"
  },
  "워크스페이스 컨테이너에 접속하지 못했습니다.": {
   "en": "Could not connect to the workspace container.",
   "es": "No se pudo conectar con el contenedor del espacio de trabajo.",
   "ja": "ワークスペースコンテナーに接続できませんでした。",
   "zh": "无法连接到工作区容器。"
  },
  "워크스페이스가 돌고 있지 않습니다 — 시작한 뒤에 받으세요.": {
   "en": "The workspace is not running. Start it, then download.",
   "es": "El espacio de trabajo no está en ejecución. Inícielo y luego descargue.",
   "ja": "ワークスペースが実行されていません。起動してからダウンロードしてください。",
   "zh": "工作区未运行。请先启动后再下载。"
  },
  "워크스페이스가 없습니다.": {
   "en": "The workspace does not exist.",
   "es": "El espacio de trabajo no existe.",
   "ja": "ワークスペースがありません。",
   "zh": "工作区不存在。"
  },
  "워크플로 파일을 찾을 수 없습니다.": {
   "en": "Workflow file not found.",
   "es": "No se encontró el archivo de flujo de trabajo.",
   "ja": "ワークフローファイルが見つかりません。",
   "zh": "找不到工作流文件。"
  },
  "워크플로우 참조를 확인하지 못해 삭제할 수 없습니다. 잠시 후 다시 시도해 주세요.": {
   "en": "Could not verify workflow references, so deletion is not possible. Please try again later.",
   "es": "No se pudieron verificar las referencias del flujo de trabajo, por lo que no se puede eliminar. Inténtelo de nuevo más tarde.",
   "ja": "ワークフローの参照を確認できないため、削除できません。しばらくしてからもう一度お試しください。",
   "zh": "无法确认工作流引用,因此无法删除。请稍后重试。"
  },
  "워크플로우가 아직 Airflow 에 반영되지 않았습니다. 그래프를 저장한 뒤 잠시(git-sync 30초 + 파싱) 후 다시 시도하세요.": {
   "en": "The workflow has not yet been applied to Airflow. After saving the graph, try again after a short while (git-sync 30 seconds + parsing).",
   "es": "El flujo de trabajo aún no se ha aplicado en Airflow. Guarde el grafo y vuelva a intentarlo transcurrido un momento (git-sync 30 segundos + análisis).",
   "ja": "ワークフローはまだAirflowに反映されていません。グラフを保存してから、しばらく(git-sync 30秒+解析)後にもう一度お試しください。",
   "zh": "工作流尚未同步到 Airflow。请保存图后稍等片刻(git-sync 30 秒 + 解析)再重试。"
  },
  "워크플로우를 찾을 수 없습니다.": {
   "en": "Workflow not found.",
   "es": "No se encontró el flujo de trabajo.",
   "ja": "ワークフローが見つかりません。",
   "zh": "找不到工作流。"
  },
  "원문 파일 저장소가 설정되지 않아 파일을 열 수 없습니다.": {
   "en": "The source file storage is not configured, so the file cannot be opened.",
   "es": "El almacenamiento de archivos originales no está configurado, por lo que no se puede abrir el archivo.",
   "ja": "原文ファイルストレージが設定されていないため、ファイルを開けません。",
   "zh": "未配置原文文件存储,因此无法打开文件。"
  },
  "원천 데이터셋 내용을 볼 권한이 없습니다.": {
   "en": "You do not have permission to view the source dataset contents.",
   "es": "No tiene permiso para ver el contenido del conjunto de datos de origen.",
   "ja": "元データセットの内容を表示する権限がありません。",
   "zh": "您无权查看源数据集内容。"
  },
  "원천 데이터셋에 버전이 없습니다 — 데이터셋 화면에서 버전(스냅샷)을 먼저 만드세요.": {
   "en": "The source dataset has no versions. Create a version (snapshot) on the dataset screen first.",
   "es": "El conjunto de datos de origen no tiene versiones. Primero cree una versión (instantánea) en la pantalla del conjunto de datos.",
   "ja": "元データセットにバージョンがありません。先にデータセット画面でバージョン(スナップショット)を作成してください。",
   "zh": "源数据集没有版本。请先在数据集页面创建版本(快照)。"
  },
  "원천 버전에서 표 형식 파일(csv·tsv·parquet·jsonl)을 찾지 못했습니다 — 파일 경로를 확인하세요.": {
   "en": "No tabular file (csv, tsv, parquet, jsonl) was found in the source version. Check the file path.",
   "es": "No se encontró ningún archivo tabular (csv, tsv, parquet, jsonl) en la versión de origen. Compruebe la ruta del archivo.",
   "ja": "元バージョンに表形式ファイル(csv・tsv・parquet・jsonl)が見つかりません。ファイルパスを確認してください。",
   "zh": "在源版本中找不到表格格式文件(csv、tsv、parquet、jsonl)。请检查文件路径。"
  },
  "월 마감 목록(플랫폼 전체 합계)은 관리자 또는 전체 조회 권한자만 볼 수 있습니다.": {
   "en": "The monthly closing list (platform-wide totals) can only be viewed by administrators or users with view-all permission.",
   "es": "La lista de cierres mensuales (totales de toda la plataforma) solo pueden verla los administradores o los usuarios con permiso de consulta global.",
   "ja": "月次締め一覧(プラットフォーム全体の合計)は、管理者または全体参照権限者のみ参照できます。",
   "zh": "月度结算列表(平台总计)仅管理员或拥有全部查看权限的用户可查看。"
  },
  "웹 UI 로 여는 시뮬레이터가 아닙니다.": {
   "en": "This is not a simulator that opens in a web UI.",
   "es": "No es un simulador que se abra con una interfaz web.",
   "ja": "Web UIで開くシミュレーターではありません。",
   "zh": "这不是通过 Web UI 打开的模拟器。"
  },
  "웹 런타임 서명이 없거나 만료되었습니다.": {
   "en": "The web runtime signature is missing or has expired.",
   "es": "La firma del runtime web falta o ha caducado.",
   "ja": "Webランタイムの署名がないか、期限切れです。",
   "zh": "Web 运行时签名缺失或已过期。"
  },
  "웹 런타임 서명이 올바르지 않습니다.": {
   "en": "The web runtime signature is invalid.",
   "es": "La firma del runtime web no es válida.",
   "ja": "Webランタイムの署名が正しくありません。",
   "zh": "Web 运行时签名无效。"
  },
  "웹 런타임 설정(AGENT_SERVICE_URL · 키)이 없습니다.": {
   "en": "The web runtime settings (AGENT_SERVICE_URL and key) are missing.",
   "es": "Faltan los ajustes del runtime web (AGENT_SERVICE_URL y clave).",
   "ja": "Webランタイムの設定(AGENT_SERVICE_URL・キー)がありません。",
   "zh": "缺少 Web 运行时设置(AGENT_SERVICE_URL 和密钥)。"
  },
  "웹 세션 키가 아직 발급되지 않았습니다.": {
   "en": "The web session key has not been issued yet.",
   "es": "La clave de sesión web aún no se ha emitido.",
   "ja": "Webセッションキーがまだ発行されていません。",
   "zh": "尚未签发 Web 会话密钥。"
  },
  "웹 세션 키가 없습니다.": {
   "en": "There is no web session key.",
   "es": "No hay clave de sesión web.",
   "ja": "Webセッションキーがありません。",
   "zh": "没有 Web 会话密钥。"
  },
  "웹 세션 키가 주입되지 않았습니다.": {
   "en": "The web session key was not injected.",
   "es": "La clave de sesión web no se ha inyectado.",
   "ja": "Webセッションキーが注入されていません。",
   "zh": "Web 会话密钥未注入。"
  },
  "웹 세션 키를 복호화할 수 없습니다. 재발급해 주세요.": {
   "en": "The web session key cannot be decrypted. Please reissue it.",
   "es": "No se puede descifrar la clave de sesión web. Vuelva a emitirla.",
   "ja": "Webセッションキーを復号できません。再発行してください。",
   "zh": "无法解密 Web 会话密钥。请重新签发。"
  },
  "웹 클라이언트가 구성되지 않은 런타임입니다.": {
   "en": "This runtime has no web client configured.",
   "es": "Este runtime no tiene un cliente web configurado.",
   "ja": "Webクライアントが構成されていないランタイムです。",
   "zh": "该运行时未配置 Web 客户端。"
  },
  "웹훅 토큰이 올바르지 않습니다.": {
   "en": "The webhook token is invalid.",
   "es": "El token del webhook no es válido.",
   "ja": "Webhookトークンが正しくありません。",
   "zh": "Webhook 令牌无效。"
  },
  "위임 토큰·서비스 토큰·대리 접속 중에는 에이전트 위임 토큰을 발급할 수 없습니다.": {
   "en": "An agent delegation token cannot be issued while using a delegation token, a service token, or impersonation.",
   "es": "No se puede emitir un token de delegación de agente mientras se usa un token de delegación, un token de servicio o un acceso en nombre de otro usuario.",
   "ja": "委任トークン・サービストークン・代理接続中はエージェント委任トークンを発行できません。",
   "zh": "使用委托令牌、服务令牌或代理访问期间,无法签发智能体委托令牌。"
  },
  "위임 토큰·서비스 토큰으로는 대리 접속할 수 없습니다.": {
   "en": "Impersonation is not possible with a delegation token or service token.",
   "es": "No se puede acceder en nombre de otro usuario con un token de delegación o un token de servicio.",
   "ja": "委任トークン・サービストークンでは代理接続できません。",
   "zh": "无法使用委托令牌或服务令牌进行代理访问。"
  },
  "위임 토큰이 주입되지 않았습니다.": {
   "en": "The delegation token was not injected.",
   "es": "El token de delegación no se ha inyectado.",
   "ja": "委任トークンが注入されていません。",
   "zh": "委托令牌未注入。"
  },
  "위쪽 축은 Y/Z": {
   "en": "Up axis is Y/Z",
   "es": "El eje vertical es Y/Z",
   "ja": "上方向の軸は Y/Z",
   "zh": "向上轴为 Y/Z"
  },
  "위험 등급 이벤트에서 자동 생성되었습니다. 구조 안전 담당자의 현장 확인이 필요합니다.": {
   "en": "Created automatically from a high-risk event. On-site inspection by the structural safety officer is required.",
   "es": "Creado automáticamente a partir de un evento de nivel de riesgo. Se requiere una inspección in situ por parte del responsable de seguridad estructural.",
   "ja": "危険等級のイベントから自動作成されました。構造安全担当者による現場確認が必要です。",
   "zh": "由危险等级事件自动生成。需要结构安全负责人进行现场确认。"
  },
  "유효하지 않은 API 키입니다.": {
   "en": "Invalid API key.",
   "es": "Clave de API no válida.",
   "ja": "無効なAPIキーです。",
   "zh": "API 密钥无效。"
  },
  "유효하지 않은 세션입니다.": {
   "en": "Invalid session.",
   "es": "Sesión no válida.",
   "ja": "無効なセッションです。",
   "zh": "会话无效。"
  },
  "유효하지 않은 토큰입니다.": {
   "en": "Invalid token.",
   "es": "Token no válido.",
   "ja": "無効なトークンです。",
   "zh": "令牌无效。"
  },
  "응답 본문이 JSON 객체가 아닙니다.": {
   "en": "The response body is not a JSON object.",
   "es": "El cuerpo de la respuesta no es un objeto JSON.",
   "ja": "レスポンス本文が JSON オブジェクトではありません。",
   "zh": "响应正文不是 JSON 对象。"
  },
  "응답 형식이 올바르지 않습니다.": {
   "en": "The response format is invalid.",
   "es": "El formato de la respuesta no es válido.",
   "ja": "応答形式が正しくありません。",
   "zh": "响应格式无效。"
  },
  "응답에 \"success\" 필드가 없습니다.": {
   "en": "The response has no \"success\" field.",
   "es": "La respuesta no tiene el campo \"success\".",
   "ja": "レスポンスに \"success\" フィールドがありません。",
   "zh": "响应中没有 \"success\" 字段。"
  },
  "응답에 access_token 이 없습니다.": {
   "en": "The response has no access_token.",
   "es": "La respuesta no contiene access_token.",
   "ja": "レスポンスに access_token がありません。",
   "zh": "响应中没有 access_token。"
  },
  "응답에 잡 id 가 없습니다.": {
   "en": "The response has no job id.",
   "es": "La respuesta no contiene el id del trabajo.",
   "ja": "応答にジョブidがありません。",
   "zh": "响应中没有作业 id。"
  },
  "이 API 키는 이 에이전트의 것이 아닙니다 — 키는 발급한 에이전트만 다룹니다.": {
   "en": "This API key does not belong to this agent. Only the agent that issued a key can manage it.",
   "es": "Esta clave de API no pertenece a este agente. Solo el agente que la emitió puede gestionarla.",
   "ja": "このAPIキーはこのエージェントのものではありません。キーは発行したエージェントのみが扱えます。",
   "zh": "此 API 密钥不属于该智能体。密钥只能由签发它的智能体管理。"
  },
  "이 CI 워크플로에는 수동 실행 트리거가 없습니다. 설정에서 CI 를 다시 저장해 워크플로를 갱신하세요.": {
   "en": "This CI workflow has no manual run trigger. Save CI again in the settings to update the workflow.",
   "es": "Este flujo de trabajo de CI no tiene un disparador de ejecución manual. Vuelva a guardar el CI en la configuración para actualizar el flujo de trabajo.",
   "ja": "このCIワークフローには手動実行トリガーがありません。設定でCIを再保存してワークフローを更新してください。",
   "zh": "该 CI 工作流没有手动运行触发器。请在设置中重新保存 CI 以更新工作流。"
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
  "이 Pod 의 로그를 읽을 권한이 없습니다.": {
   "en": "You do not have permission to read the logs of this Pod.",
   "es": "No tiene permiso para leer los registros de este Pod.",
   "ja": "このPodのログを読む権限がありません。",
   "zh": "您无权读取此 Pod 的日志。"
  },
  "이 개발 프로젝트에서 다른 실행이 돌고 있습니다 — 끝난 뒤에 시작하세요.": {
   "en": "Another run is in progress in this development project. Start after it finishes.",
   "es": "Hay otra ejecución en curso en este proyecto de desarrollo. Inicie una vez que termine.",
   "ja": "この開発プロジェクトでは別の実行が進行中です。完了してから開始してください。",
   "zh": "此开发项目中有其他运行正在进行。请在其结束后再启动。"
  },
  "이 개발환경에 적용된 CI 워크플로가 없습니다.": {
   "en": "No CI workflow is applied to this development environment.",
   "es": "Este entorno de desarrollo no tiene ningún flujo de trabajo de CI aplicado.",
   "ja": "この開発環境に適用されているCIワークフローがありません。",
   "zh": "此开发环境未应用任何 CI 工作流。"
  },
  "이 개발환경은 플랫폼이 만든 저장소를 쓰지 않습니다. 외부 저장소는 서버가 대신 조회하지 않습니다.": {
   "en": "This development environment does not use a repository created by the platform. The server does not query external repositories on your behalf.",
   "es": "Este entorno de desarrollo no usa un repositorio creado por la plataforma. El servidor no consulta repositorios externos en su nombre.",
   "ja": "この開発環境はプラットフォームが作成したリポジトリを使用していません。外部リポジトリはサーバーが代わりに参照しません。",
   "zh": "此开发环境未使用平台创建的仓库。服务器不会代为查询外部仓库。"
  },
  "이 개발환경을 볼 수 없습니다.": {
   "en": "You cannot view this development environment.",
   "es": "No puede ver este entorno de desarrollo.",
   "ja": "この開発環境を表示できません。",
   "zh": "您无法查看此开发环境。"
  },
  "이 개발환경의 템플릿을 관리할 권한이 없습니다.": {
   "en": "You do not have permission to manage the templates of this development environment.",
   "es": "No tiene permiso para gestionar las plantillas de este entorno de desarrollo.",
   "ja": "この開発環境のテンプレートを管理する権限がありません。",
   "zh": "您无权管理此开发环境的模板。"
  },
  "이 경로는 agent-service 만 부를 수 있습니다.": {
   "en": "This path can only be called by agent-service.",
   "es": "Esta ruta solo puede ser invocada por agent-service.",
   "ja": "このパスはagent-serviceのみ呼び出せます。",
   "zh": "此路径只能由 agent-service 调用。"
  },
  "이 경로는 그 에이전트의 실행기만 부를 수 있습니다.": {
   "en": "This path can only be called by that agent's runner.",
   "es": "Esta ruta solo puede ser invocada por el ejecutor de ese agente.",
   "ja": "このパスはそのエージェントの実行機のみ呼び出せます。",
   "zh": "此路径只能由该智能体的执行器调用。"
  },
  "이 네임스페이스를 고른 작업공간과 스크립트 샌드박스에서 마운트": {
   "en": "Mounted in workspaces and script sandboxes that select this namespace",
   "es": "Se monta en los espacios de trabajo y sandboxes de scripts que seleccionan este espacio de nombres",
   "ja": "このネームスペースを選択したワークスペースとスクリプトサンドボックスでマウント",
   "zh": "在选择此命名空间的工作区和脚本沙箱中挂载"
  },
  "이 대화의 트레이스가 아닙니다.": {
   "en": "This is not a trace of this conversation.",
   "es": "No es un trace de esta conversación.",
   "ja": "この会話のトレースではありません。",
   "zh": "这不是此对话的追踪记录。"
  },
  "이 대화창은 파일 첨부를 받지 않습니다.": {
   "en": "This chat window does not accept file attachments.",
   "es": "Esta ventana de conversación no admite archivos adjuntos.",
   "ja": "この会話ウィンドウはファイル添付を受け付けません。",
   "zh": "此对话窗口不接受文件附件。"
  },
  "이 데이터셋의 라벨링 프로젝트를 관리할 권한이 없습니다(데이터셋 관리자·만든 사람만).": {
   "en": "You do not have permission to manage the labeling project of this dataset (dataset administrators and the creator only).",
   "es": "No tiene permiso para gestionar el proyecto de etiquetado de este conjunto de datos (solo los administradores del conjunto de datos y su creador).",
   "ja": "このデータセットのラベリングプロジェクトを管理する権限がありません(データセット管理者・作成者のみ)。",
   "zh": "您无权管理此数据集的标注项目(仅数据集管理员和创建者)。"
  },
  "이 런타임은 멀티 모델을 지원하지 않아 모델을 1건만 등록할 수 있습니다.": {
   "en": "This runtime does not support multiple models, so only one model can be registered.",
   "es": "Este runtime no admite múltiples modelos, por lo que solo se puede registrar un modelo.",
   "ja": "このランタイムはマルチモデルをサポートしていないため、モデルは1件のみ登録できます。",
   "zh": "此运行时不支持多模型,因此只能注册 1 个模型。"
  },
  "이 메뉴를 볼 권한이 없습니다.": {
   "en": "You do not have permission to view this menu.",
   "es": "No tiene permiso para ver este menú.",
   "ja": "このメニューを表示する権限がありません。",
   "zh": "您无权查看此菜单。"
  },
  "이 모델에 이미 운영 승격 결재가 진행 중입니다. 완료 후 다시 요청하세요.": {
   "en": "A production promotion approval is already in progress for this model. Request again after it completes.",
   "es": "Ya hay una aprobación de promoción a producción en curso para este modelo. Vuelva a solicitarla cuando termine.",
   "ja": "このモデルでは既に本番昇格の承認が進行中です。完了後にもう一度申請してください。",
   "zh": "此模型已有生产晋升审批正在进行。请在其完成后再申请。"
  },
  "이 모델을 참조하는 서빙이 있어 삭제할 수 없습니다.": {
   "en": "This model cannot be deleted because servings reference it.",
   "es": "Este modelo no se puede eliminar porque hay servings que lo referencian.",
   "ja": "このモデルを参照しているサービングがあるため、削除できません。",
   "zh": "有服务引用此模型,因此无法删除。"
  },
  "이 배포를 참조하는 리소스가 있어 삭제할 수 없습니다.": {
   "en": "This deployment cannot be deleted because resources reference it.",
   "es": "Este despliegue no se puede eliminar porque hay recursos que lo referencian.",
   "ja": "このデプロイを参照しているリソースがあるため、削除できません。",
   "zh": "有资源引用此部署,因此无法删除。"
  },
  "이 버전에 결재 대기 중인 승격 요청이 있습니다.": {
   "en": "This version has a promotion request awaiting approval.",
   "es": "Esta versión tiene una solicitud de promoción pendiente de aprobación.",
   "ja": "このバージョンには承認待ちの昇格リクエストがあります。",
   "zh": "此版本有等待审批的晋升请求。"
  },
  "이 버전에 없는 합성사용자: ": {
   "en": "Synthetic users not in this version: ",
   "es": "Usuarios sintéticos que no están en esta versión: ",
   "ja": "このバージョンにない合成ユーザー: ",
   "zh": "此版本中不存在的合成用户: "
  },
  "이 버전을 참조하는 서빙이 있어 삭제할 수 없습니다.": {
   "en": "This version cannot be deleted because servings reference it.",
   "es": "Esta versión no se puede eliminar porque hay servings que la referencian.",
   "ja": "このバージョンを参照しているサービングがあるため、削除できません。",
   "zh": "有服务引用此版本,因此无法删除。"
  },
  "이 볼륨은 만든 사람이나 관리자만 바꿀 수 있습니다.": {
   "en": "This volume can only be changed by its creator or an administrator.",
   "es": "Este volumen solo puede ser modificado por su creador o por un administrador.",
   "ja": "このボリュームは作成者または管理者のみ変更できます。",
   "zh": "此卷只能由创建者或管理员修改。"
  },
  "이 빌드는 아직 이미지가 없습니다 — 빌드가 끝난 뒤 배포하세요.": {
   "en": "This build has no image yet. Deploy after the build finishes.",
   "es": "Esta compilación aún no tiene imagen. Despliegue cuando termine la compilación.",
   "ja": "このビルドにはまだイメージがありません。ビルドが完了してからデプロイしてください。",
   "zh": "此构建尚无镜像。请在构建完成后再部署。"
  },
  "이 빌드에는 하네스 저장소가 없습니다. 빌드를 다시 생성해 주세요.": {
   "en": "This build has no harness repository. Please regenerate the build.",
   "es": "Esta compilación no tiene repositorio de harness. Vuelva a generar la compilación.",
   "ja": "このビルドにはハーネスリポジトリがありません。ビルドを再作成してください。",
   "zh": "此构建没有 harness 仓库。请重新生成构建。"
  },
  "이 서비스 이미지에 git 이 없습니다.": {
   "en": "git is not installed in this service image.",
   "es": "Esta imagen de servicio no incluye git.",
   "ja": "このサービスイメージにはgitがありません。",
   "zh": "此服务镜像中没有 git。"
  },
  "이 서비스에는 시스템 제공 키가 등록되어 있지 않습니다. 설정 관리의 ExternalAiSystemKeys 에 키를 등록하거나 사용자 키를 입력하세요.": {
   "en": "No system-provided key is registered for this service. Register a key in ExternalAiSystemKeys under settings management, or enter your own key.",
   "es": "No hay ninguna clave proporcionada por el sistema registrada para este servicio. Registre una clave en ExternalAiSystemKeys en la gestión de configuración o introduzca una clave propia.",
   "ja": "このサービスにはシステム提供キーが登録されていません。設定管理のExternalAiSystemKeysにキーを登録するか、ユーザーキーを入力してください。",
   "zh": "此服务未注册系统提供的密钥。请在设置管理的 ExternalAiSystemKeys 中注册密钥,或输入用户密钥。"
  },
  "이 서빙에서 이미 배치 추론이 돌고 있습니다 — 끝나거나 취소한 뒤 다시 시작하세요.": {
   "en": "Batch inference is already running on this serving. Start again after it finishes or is cancelled.",
   "es": "Ya hay una inferencia por lotes en ejecución en este serving. Vuelva a iniciar cuando termine o se cancele.",
   "ja": "このサービングでは既にバッチ推論が実行中です。完了またはキャンセルしてからもう一度開始してください。",
   "zh": "此服务上已有批量推理正在运行。请在其结束或取消后再启动。"
  },
  "이 서빙은 chat 호출을 지원하지 않습니다 — 외부 서빙이거나 파라미터 chat-format=openai(또는 engine=vllm) 인 내부 서빙이어야 합니다.": {
   "en": "This serving does not support chat calls. It must be an external serving, or an internal serving with the parameter chat-format=openai (or engine=vllm).",
   "es": "Este serving no admite llamadas chat. Debe ser un serving externo o un serving interno con el parámetro chat-format=openai (o engine=vllm).",
   "ja": "このサービングはchat呼び出しをサポートしていません。外部サービング、またはパラメーターchat-format=openai(またはengine=vllm)の内部サービングである必要があります。",
   "zh": "此服务不支持 chat 调用。必须是外部服务,或参数为 chat-format=openai(或 engine=vllm)的内部服务。"
  },
  "이 서빙은 embed 를 제공하지 않습니다(내부 런타임 서빙 전용).": {
   "en": "This serving does not provide embed (internal runtime servings only).",
   "es": "Este serving no ofrece embed (solo para servings de runtime interno).",
   "ja": "このサービングは embed を提供していません (内部ランタイムのサービング専用)。",
   "zh": "此服务不提供 embed (仅限内部运行时服务)。"
  },
  "이 서빙은 rerank 를 제공하지 않습니다(내부 런타임 서빙 전용).": {
   "en": "This serving does not provide rerank (internal runtime servings only).",
   "es": "Este serving no ofrece rerank (solo para servings de runtime interno).",
   "ja": "このサービングはrerankを提供していません(内部ランタイムサービング専用)。",
   "zh": "此服务不提供 rerank(仅限内部运行时服务)。"
  },
  "이 서빙은 외부 LLM 라우팅이 허용되지 않았습니다.": {
   "en": "External LLM routing is not allowed for this serving.",
   "es": "No se permite el enrutamiento a LLM externos en este serving.",
   "ja": "このサービングでは外部LLMルーティングが許可されていません。",
   "zh": "此服务不允许外部 LLM 路由。"
  },
  "이 서빙은 피처 조회가 필수입니다 — 본문에 entity(조인 키 값)를 넣으세요.": {
   "en": "This serving requires a feature lookup. Include entity (the join key value) in the request body.",
   "es": "Este serving requiere una consulta de características. Incluya entity (el valor de la clave de unión) en el cuerpo de la solicitud.",
   "ja": "このサービングはフィーチャー参照が必須です。本文にentity(結合キーの値)を含めてください。",
   "zh": "此服务必须进行特征查询。请在请求体中包含 entity(连接键值)。"
  },
  "이 세트는 이미 실행 중입니다. 끝난 뒤 다시 실행하세요.": {
   "en": "This set is already running. Run it again after it finishes.",
   "es": "Este conjunto ya está en ejecución. Vuelva a ejecutarlo cuando termine.",
   "ja": "このセットは既に実行中です。完了してからもう一度実行してください。",
   "zh": "此集合已在运行。请在其结束后再运行。"
  },
  "이 세트는 이미 질문을 만드는 중입니다.": {
   "en": "This set is already generating questions.",
   "es": "Este conjunto ya está generando preguntas.",
   "ja": "このセットは既に質問を生成中です。",
   "zh": "此集合已在生成问题。"
  },
  "이 시크릿은 복사 기능 전에 저장돼 다시 꺼낼 수 없습니다. 수정에서 한 번 다시 입력하면 그때부터 복사할 수 있습니다.": {
   "en": "This secret was saved before the copy feature existed and cannot be retrieved. Enter it once more in Edit and it can be copied from then on.",
   "es": "Este secreto se guardó antes de la función de copia y no se puede recuperar. Vuelva a introducirlo una vez en Editar y podrá copiarlo a partir de entonces.",
   "ja": "このシークレットはコピー機能の追加前に保存されたため、取り出せません。編集で一度入力し直すと、それ以降コピーできます。",
   "zh": "此密钥是在复制功能推出之前保存的,无法再取出。请在编辑中重新输入一次,之后即可复制。"
  },
  "이 에이전트는 소셜 로그인을 쓰지 않습니다.": {
   "en": "This agent does not use social login.",
   "es": "Este agente no usa inicio de sesión social.",
   "ja": "このエージェントはソーシャルログインを使用しません。",
   "zh": "此智能体不使用社交登录。"
  },
  "이 에이전트는 예전 구조(사용자 저장소 안의 폴더)의 하네스를 씁니다 — 소스 저장소를 만들지 않습니다.": {
   "en": "This agent uses a harness from the legacy structure (a folder inside the user repository). No source repository is created.",
   "es": "Este agente usa un harness de la estructura anterior (una carpeta dentro del repositorio del usuario). No se crea un repositorio de código fuente.",
   "ja": "このエージェントは旧構造(ユーザーリポジトリ内のフォルダー)のハーネスを使用しています。ソースリポジトリは作成されません。",
   "zh": "此智能体使用旧结构(用户仓库内的文件夹)的 harness,不会创建源代码仓库。"
  },
  "이 에이전트는 웹 첨부가 꺼져 있습니다.": {
   "en": "Web attachments are turned off for this agent.",
   "es": "Los adjuntos web están desactivados para este agente.",
   "ja": "このエージェントはWeb添付が無効になっています。",
   "zh": "此智能体已关闭 Web 附件。"
  },
  "이 에이전트는 저장소 틀(program.config.debugWorkspace)을 등록하지 않았습니다 — 실행 상세의 '이 실행 디버그' 로 여세요.": {
   "en": "This agent has not registered a repository template (program.config.debugWorkspace). Open it with 'Debug this run' in the run details.",
   "es": "Este agente no ha registrado una plantilla de repositorio (program.config.debugWorkspace). Ábralo con «Depurar esta ejecución» en los detalles de la ejecución.",
   "ja": "このエージェントはリポジトリの雛形(program.config.debugWorkspace)を登録していません。実行詳細の「この実行をデバッグ」から開いてください。",
   "zh": "此智能体未注册仓库模板(program.config.debugWorkspace)。请通过运行详情中的“调试此运行”打开。"
  },
  "이 에이전트는 첨부 → 지식 등록 도구가 꺼져 있습니다.": {
   "en": "The attachment-to-knowledge registration tool is turned off for this agent.",
   "es": "La herramienta de registro de adjuntos en el conocimiento está desactivada para este agente.",
   "ja": "このエージェントは添付→ナレッジ登録ツールが無効になっています。",
   "zh": "此智能体已关闭“附件 → 知识注册”工具。"
  },
  "이 에이전트는 파일 첨부가 꺼져 있습니다(설정 탭).": {
   "en": "File attachments are turned off for this agent (Settings tab).",
   "es": "Los archivos adjuntos están desactivados para este agente (pestaña Configuración).",
   "ja": "このエージェントはファイル添付が無効になっています(設定タブ)。",
   "zh": "此智能体已关闭文件附件(设置选项卡)。"
  },
  "이 에이전트는 회원 가입을 쓰지 않습니다.": {
   "en": "This agent does not use member sign-up.",
   "es": "Este agente no usa el registro de miembros.",
   "ja": "このエージェントは会員登録を使用しません。",
   "zh": "此智能体不使用会员注册。"
  },
  "이 에이전트는 회원 로그인을 쓰지 않습니다.": {
   "en": "This agent does not use member login.",
   "es": "Este agente no usa el inicio de sesión de miembros.",
   "ja": "このエージェントは会員ログインを使用しません。",
   "zh": "此智能体不使用会员登录。"
  },
  "이 에이전트에 연결된 지식에만 등록할 수 있습니다.": {
   "en": "You can only register to knowledge connected to this agent.",
   "es": "Solo se puede registrar en el conocimiento conectado a este agente.",
   "ja": "このエージェントに接続されているナレッジにのみ登録できます。",
   "zh": "只能注册到与此智能体关联的知识库。"
  },
  "이 에이전트에는 아직 소스 저장소가 없습니다 — 구성을 저장하거나 관리자에게 백필을 요청하세요.": {
   "en": "This agent does not have a source repository yet. Save the configuration or ask an administrator to run a backfill.",
   "es": "Este agente aún no tiene repositorio de código fuente. Guarde la configuración o solicite a un administrador que ejecute un backfill.",
   "ja": "このエージェントにはまだソースリポジトリがありません。構成を保存するか、管理者にバックフィルを依頼してください。",
   "zh": "此智能体尚无源代码仓库。请保存配置或请管理员执行回填。"
  },
  "이 에이전트에는 아직 소스 저장소가 없습니다.": {
   "en": "This agent does not have a source repository yet.",
   "es": "Este agente aún no tiene repositorio de código fuente.",
   "ja": "このエージェントにはまだソースリポジトリがありません。",
   "zh": "此智能体尚无源代码仓库。"
  },
  "이 에이전트에는 하네스 저장소가 없습니다. Gitea 연동이 켜진 뒤 만들어진 에이전트만 하네스를 관리할 수 있습니다.": {
   "en": "This agent has no harness repository. Only agents created after Gitea integration was enabled can manage a harness.",
   "es": "Este agente no tiene repositorio de harness. Solo los agentes creados después de activar la integración con Gitea pueden gestionar un harness.",
   "ja": "このエージェントにはハーネスリポジトリがありません。Gitea連携が有効になった後に作成されたエージェントのみハーネスを管理できます。",
   "zh": "此智能体没有 harness 仓库。只有在启用 Gitea 集成之后创建的智能体才能管理 harness。"
  },
  "이 에이전트의 디버그 세션이 이미 열려 있습니다 — 끝낸 뒤에 여세요.": {
   "en": "A debug session for this agent is already open. Open a new one after it ends.",
   "es": "Ya hay una sesión de depuración abierta para este agente. Abra otra cuando termine.",
   "ja": "このエージェントのデバッグセッションは既に開いています。終了してから開いてください。",
   "zh": "此智能体的调试会话已打开。请在其结束后再打开。"
  },
  "이 에이전트의 실행이 아직 돌고 있습니다 — 끝나거나 취소한 뒤에 시작하세요.": {
   "en": "A run of this agent is still in progress. Start after it finishes or is cancelled.",
   "es": "Una ejecución de este agente sigue en curso. Inicie otra cuando termine o se cancele.",
   "ja": "このエージェントの実行がまだ進行中です。完了またはキャンセルしてから開始してください。",
   "zh": "此智能体的运行仍在进行。请在其结束或取消后再启动。"
  },
  "이 에이전트의 웹 런타임만 부를 수 있습니다.": {
   "en": "Only the web runtime of this agent can call this.",
   "es": "Solo el runtime web de este agente puede llamar a esto.",
   "ja": "このエージェントのWebランタイムのみ呼び出せます。",
   "zh": "只有此智能体的 Web 运行时可以调用。"
  },
  "이 에이전트의 회원 realm 이 없습니다.": {
   "en": "This agent has no member realm.",
   "es": "Este agente no tiene realm de miembros.",
   "ja": "このエージェントには会員realmがありません。",
   "zh": "此智能体没有会员 realm。"
  },
  "이 외부 에이전트에는 프로그램 팩이 없습니다 — 등록할 때 program 을 주세요.": {
   "en": "This external agent has no program pack. Provide program when registering.",
   "es": "Este agente externo no tiene paquete de programa. Indique program al registrarlo.",
   "ja": "この外部エージェントにはプログラムパックがありません。登録時にprogramを指定してください。",
   "zh": "此外部智能体没有程序包。请在注册时提供 program。"
  },
  "이 외부 에이전트에는 프로그램 팩이 없습니다 — 이 플랫폼에서 돌릴 수 없습니다.": {
   "en": "This external agent has no program pack. It cannot run on this platform.",
   "es": "Este agente externo no tiene paquete de programa. No se puede ejecutar en esta plataforma.",
   "ja": "この外部エージェントにはプログラムパックがありません。このプラットフォームでは実行できません。",
   "zh": "此外部智能体没有程序包,无法在本平台上运行。"
  },
  "이 워크플로우의 필수 입력값이 빠졌습니다: ": {
   "en": "Required input values for this workflow are missing: ",
   "es": "Faltan valores de entrada obligatorios de este flujo de trabajo: ",
   "ja": "このワークフローの必須入力値が不足しています: ",
   "zh": "此工作流缺少必填输入值: "
  },
  "이 워크플로우의 필수 파일 입력이 빠졌습니다: ": {
   "en": "Required file inputs for this workflow are missing: ",
   "es": "Faltan entradas de archivo obligatorias de este flujo de trabajo: ",
   "ja": "このワークフローの必須ファイル入力が不足しています: ",
   "zh": "此工作流缺少必填文件输入: "
  },
  "이 이미지는 등록한 사람이나 관리자만 바꿀 수 있습니다.": {
   "en": "This image can only be changed by the person who registered it or an administrator.",
   "es": "Esta imagen solo puede ser modificada por quien la registró o por un administrador.",
   "ja": "このイメージは登録者または管理者のみ変更できます。",
   "zh": "此镜像只能由注册者或管理员修改。"
  },
  "이 이미지의 최소 요구를 채우지 않거나 시뮬레이터용이 아닌 리소스 카탈로그입니다.": {
   "en": "This is a resource catalog that does not meet this image's minimum requirements or is not for simulators.",
   "es": "Es un catálogo de recursos que no cumple los requisitos mínimos de esta imagen o no es para simuladores.",
   "ja": "このイメージの最小要件を満たしていない、またはシミュレーター用ではないリソースカタログです。",
   "zh": "该资源目录不满足此镜像的最低要求,或不是模拟器专用。"
  },
  "이 작업을 수행할 권한이 없습니다.": {
   "en": "You do not have permission to perform this action.",
   "es": "No tiene permiso para realizar esta acción.",
   "ja": "この操作を実行する権限がありません。",
   "zh": "您无权执行此操作。"
  },
  "이 작업의 학습 잡은 제출한 사람이나 관리자만 취소할 수 있습니다.": {
   "en": "The training job of this task can only be cancelled by the person who submitted it or an administrator.",
   "es": "El trabajo de entrenamiento de esta tarea solo puede ser cancelado por quien lo envió o por un administrador.",
   "ja": "この作業の学習ジョブは、送信者または管理者のみキャンセルできます。",
   "zh": "此任务的训练作业只能由提交者或管理员取消。"
  },
  "이 제공자에는 저장된 Client Secret 이 없습니다.": {
   "en": "This provider has no stored Client Secret.",
   "es": "Este proveedor no tiene un Client Secret almacenado.",
   "ja": "このプロバイダーには保存されたClient Secretがありません。",
   "zh": "此提供方没有已保存的 Client Secret。"
  },
  "이 카탈로그에서 선택하지 않은 도구입니다(정책 전에 거절).": {
   "en": "This tool was not selected from this catalog (rejected before policy evaluation).",
   "es": "Esta herramienta no se seleccionó de este catálogo (rechazada antes de aplicar la política).",
   "ja": "このカタログで選択されていないツールです(ポリシー適用前に拒否)。",
   "zh": "此工具未从该目录中选择(在策略评估前已拒绝)。"
  },
  "이 클러스터에 등록된 kubeconfig 가 없습니다. 클러스터 관리에서 등록하세요.": {
   "en": "No kubeconfig is registered for this cluster. Register one in Cluster Management.",
   "es": "No hay ningún kubeconfig registrado para este clúster. Regístrelo en la gestión de clústeres.",
   "ja": "このクラスターに登録されたkubeconfigがありません。クラスター管理で登録してください。",
   "zh": "此集群未注册 kubeconfig。请在集群管理中注册。"
  },
  "이 클러스터에는 작업 공간을 만들 수 있는 네임스페이스가 없습니다 — 관리자 메뉴 '네임스페이스 권한 설정'에서 그 클러스터를 골라 '작업공간 실행' 을 켜야 합니다.": {
   "en": "This cluster has no namespace in which workspaces can be created. In the admin menu 'Namespace Permission Settings', select the cluster and turn on 'Run workspaces'.",
   "es": "Este clúster no tiene ningún espacio de nombres en el que se puedan crear espacios de trabajo. En el menú de administrador «Configuración de permisos de espacios de nombres», seleccione el clúster y active «Ejecutar espacios de trabajo».",
   "ja": "このクラスターにはワークスペースを作成できるネームスペースがありません。管理者メニューの「ネームスペース権限設定」でそのクラスターを選択し、「ワークスペース実行」を有効にしてください。",
   "zh": "此集群没有可创建工作区的命名空间。请在管理员菜单“命名空间权限设置”中选择该集群并开启“运行工作区”。"
  },
  "이 템플릿을 삭제할 권한이 없습니다.": {
   "en": "You do not have permission to delete this template.",
   "es": "No tiene permiso para eliminar esta plantilla.",
   "ja": "このテンプレートを削除する権限がありません。",
   "zh": "您无权删除此模板。"
  },
  "이 프로젝트의 멤버가 아니거나 프로젝트 소속을 확인할 수 없습니다.": {
   "en": "You are not a member of this project, or project membership cannot be verified.",
   "es": "No es miembro de este proyecto o no se puede verificar la pertenencia al proyecto.",
   "ja": "このプロジェクトのメンバーではないか、プロジェクトの所属を確認できません。",
   "zh": "您不是此项目的成员,或无法确认项目归属。"
  },
  "이 학습에는 오브젝트 스토리지 데이터셋이 없어 결과를 읽을 위치가 없습니다.": {
   "en": "This training has no object storage dataset, so there is no location to read the results from.",
   "es": "Este entrenamiento no tiene un conjunto de datos de almacenamiento de objetos, por lo que no hay ubicación de la que leer los resultados.",
   "ja": "この学習にはオブジェクトストレージのデータセットがないため、結果を読み取る場所がありません。",
   "zh": "此训练没有对象存储数据集,因此没有可读取结果的位置。"
  },
  "이 항목은 편집할 수 없습니다.": {
   "en": "This item cannot be edited.",
   "es": "Este elemento no se puede editar.",
   "ja": "この項目は編集できません。",
   "zh": "此项目无法编辑。"
  },
  "이 환경에서는 샌드박스 실행이 비활성화되어 있습니다.": {
   "en": "Sandbox execution is disabled in this environment.",
   "es": "La ejecución en sandbox está desactivada en este entorno.",
   "ja": "この環境ではサンドボックス実行が無効になっています。",
   "zh": "此环境已禁用沙箱执行。"
  },
  "이 환경은 보기만 할 수 있습니다 — 신청자와 관리자만 바꿀 수 있습니다.": {
   "en": "This environment is view-only. Only the requester and administrators can change it.",
   "es": "Este entorno es de solo lectura. Solo el solicitante y los administradores pueden modificarlo.",
   "ja": "この環境は閲覧のみ可能です。申請者と管理者のみ変更できます。",
   "zh": "此环境为只读。只有申请人和管理员可以修改。"
  },
  "이름에 제어 문자를 쓸 수 없습니다.": {
   "en": "Control characters cannot be used in the name.",
   "es": "No se pueden usar caracteres de control en el nombre.",
   "ja": "名前に制御文字は使用できません。",
   "zh": "名称中不能使用控制字符。"
  },
  "이름은 100자 이하로 입력해 주세요.": {
   "en": "Enter a name of 100 characters or fewer.",
   "es": "Introduzca un nombre de 100 caracteres como máximo.",
   "ja": "名前は100文字以内で入力してください。",
   "zh": "请输入不超过 100 个字符的名称。"
  },
  "이름을 입력해 주세요.": {
   "en": "Please enter a name.",
   "es": "Introduzca un nombre.",
   "ja": "名前を入力してください。",
   "zh": "请输入名称。"
  },
  "이메일 동의항목은 사업자 정보를 등록한 **비즈니스 앱** 이라야 '필수 동의' 로 받을 수 있습니다. 개인 개발용 앱이면 이메일이 비어 로그인에 실패할 수 있습니다.": {
   "en": "The email consent item can be set to 'Required consent' only for a **business app** with registered business information. For a personal development app, the email may be empty and login may fail.",
   "es": "El elemento de consentimiento de correo solo puede establecerse como 'Consentimiento obligatorio' en una **app empresarial** con datos de empresa registrados. En una app de desarrollo personal, el correo puede quedar vacío y el inicio de sesión fallar.",
   "ja": "メールの同意項目は、事業者情報を登録した **ビジネスアプリ** でなければ「必須同意」にできません。個人開発用アプリの場合、メールが空になりログインに失敗することがあります。",
   "zh": "只有登记了企业信息的 **企业应用** 才能将邮箱同意项设为“必须同意”。如果是个人开发用应用，邮箱可能为空，导致登录失败。"
  },
  "이메일 또는 비밀번호가 올바르지 않습니다.": {
   "en": "The email or password is incorrect.",
   "es": "El correo electrónico o la contraseña son incorrectos.",
   "ja": "メールアドレスまたはパスワードが正しくありません。",
   "zh": "邮箱或密码不正确。"
  },
  "이메일 주소 형식이 올바르지 않습니다.": {
   "en": "The email address format is invalid.",
   "es": "El formato de la dirección de correo electrónico no es válido.",
   "ja": "メールアドレスの形式が正しくありません。",
   "zh": "邮箱地址格式无效。"
  },
  "이메일 주소를 '필수' 로 체크하지 않으면 로그인은 되지만 플랫폼 계정을 만들 수 없습니다(이메일로 사용자를 맞추기 때문입니다).": {
   "en": "If email address is not checked as 'Required', login works but a platform account cannot be created (because users are matched by email).",
   "es": "Si la dirección de correo no se marca como 'Obligatorio', el inicio de sesión funciona pero no se puede crear la cuenta de la plataforma (porque los usuarios se vinculan por correo).",
   "ja": "メールアドレスを「必須」にチェックしないと、ログインはできてもプラットフォームアカウントを作成できません(メールでユーザーを照合するためです)。",
   "zh": "如果未将邮箱地址勾选为“必须”，虽然可以登录，但无法创建平台账号(因为是通过邮箱匹配用户的)。"
  },
  "이미 가입한 이메일입니다.": {
   "en": "This email is already registered.",
   "es": "Este correo electrónico ya está registrado.",
   "ja": "既に登録されているメールアドレスです。",
   "zh": "该邮箱已注册。"
  },
  "이미 가입한 이메일입니다. 로그인하거나 비밀번호 찾기를 이용해 주세요.": {
   "en": "This email is already registered. Please sign in or use password recovery.",
   "es": "Este correo electrónico ya está registrado. Inicie sesión o use la recuperación de contraseña.",
   "ja": "既に登録されているメールアドレスです。ログインするか、パスワードの再設定をご利用ください。",
   "zh": "该邮箱已注册。请登录或使用找回密码。"
  },
  "이미 가입한 이메일입니다. 로그인해 주세요.": {
   "en": "This email is already registered. Please sign in.",
   "es": "Este correo electrónico ya está registrado. Inicie sesión.",
   "ja": "既に登録されているメールアドレスです。ログインしてください。",
   "zh": "该邮箱已注册。请登录。"
  },
  "이미 가입한 이메일입니다. 이메일 · 비밀번호로 로그인해 주세요.": {
   "en": "This email is already registered. Please sign in with your email and password.",
   "es": "Este correo electrónico ya está registrado. Inicie sesión con su correo electrónico y contraseña.",
   "ja": "既に登録されているメールアドレスです。メールアドレスとパスワードでログインしてください。",
   "zh": "该邮箱已注册。请使用邮箱和密码登录。"
  },
  "이미 결과가 기록된 호출입니다.": {
   "en": "A result has already been recorded for this call.",
   "es": "Ya se ha registrado un resultado para esta llamada.",
   "ja": "既に結果が記録された呼び出しです。",
   "zh": "此调用已记录结果。"
  },
  "이미 끝난 배치입니다.": {
   "en": "This batch has already finished.",
   "es": "Este lote ya ha finalizado.",
   "ja": "既に終了したバッチです。",
   "zh": "此批次已结束。"
  },
  "이미 끝난 실험입니다.": {
   "en": "This experiment has already finished.",
   "es": "Este experimento ya ha finalizado.",
   "ja": "既に終了した実験です。",
   "zh": "此实验已结束。"
  },
  "이미 끝난 작업입니다.": {
   "en": "This job has already finished.",
   "es": "Este trabajo ya ha finalizado.",
   "ja": "既に終了したジョブです。",
   "zh": "此作业已结束。"
  },
  "이미 닫히거나 병합된 PR 입니다.": {
   "en": "This PR is already closed or merged.",
   "es": "Este PR ya está cerrado o fusionado.",
   "ja": "既にクローズまたはマージされたPRです。",
   "zh": "此 PR 已关闭或已合并。"
  },
  "이미 동기화가 진행 중입니다.": {
   "en": "Synchronization is already in progress.",
   "es": "La sincronización ya está en curso.",
   "ja": "既に同期が進行中です。",
   "zh": "同步已在进行中。"
  },
  "이미 마감한 달입니다.": {
   "en": "This month has already been closed.",
   "es": "Este mes ya está cerrado.",
   "ja": "既に締め済みの月です。",
   "zh": "该月份已结算。"
  },
  "이미 생성 중입니다.": {
   "en": "Creation is already in progress.",
   "es": "Ya se está creando.",
   "ja": "既に作成中です。",
   "zh": "已在创建中。"
  },
  "이미 실행된 처리 요청은 고칠 수 없습니다 — 새 요청을 만드세요.": {
   "en": "A processing request that has already run cannot be edited. Create a new request.",
   "es": "Una solicitud de procesamiento que ya se ejecutó no se puede modificar. Cree una nueva solicitud.",
   "ja": "既に実行された処理リクエストは編集できません。新しいリクエストを作成してください。",
   "zh": "已执行的处理请求无法修改。请创建新请求。"
  },
  "이미 실행된 처리 요청입니다.": {
   "en": "This processing request has already been executed.",
   "es": "Esta solicitud de procesamiento ya se ejecutó.",
   "ja": "既に実行された処理リクエストです。",
   "zh": "此处理请求已执行。"
  },
  "이미 연결된 볼륨입니다.": {
   "en": "This volume is already connected.",
   "es": "Este volumen ya está conectado.",
   "ja": "既に接続されているボリュームです。",
   "zh": "该卷已连接。"
  },
  "이미 연결된 포트입니다.": {
   "en": "This port is already connected.",
   "es": "Este puerto ya está conectado.",
   "ja": "既に接続されているポートです。",
   "zh": "该端口已连接。"
  },
  "이미 워크스페이스가 있습니다. 초기화 후 다시 생성하세요.": {
   "en": "A workspace already exists. Reset it and create it again.",
   "es": "Ya existe un espacio de trabajo. Restablézcalo y vuelva a crearlo.",
   "ja": "既にワークスペースがあります。初期化してから再作成してください。",
   "zh": "工作区已存在。请重置后再创建。"
  },
  "이미 이 데이터셋의 라벨링 프로젝트가 있습니다.": {
   "en": "A labeling project already exists for this dataset.",
   "es": "Ya existe un proyecto de etiquetado para este conjunto de datos.",
   "ja": "このデータセットのラベリングプロジェクトは既に存在します。",
   "zh": "此数据集已有标注项目。"
  },
  "이미 저장이 진행 중입니다.": {
   "en": "Saving is already in progress.",
   "es": "Ya se está guardando.",
   "ja": "既に保存が進行中です。",
   "zh": "保存已在进行中。"
  },
  "이미 존재하는 학습 잡 id 입니다.": {
   "en": "This training job id already exists.",
   "es": "Ya existe este id de trabajo de entrenamiento.",
   "ja": "既に存在する学習ジョブidです。",
   "zh": "该训练作业 id 已存在。"
  },
  "이미 존재하는 항목입니다.": {
   "en": "This item already exists.",
   "es": "Este elemento ya existe.",
   "ja": "既に存在する項目です。",
   "zh": "该项目已存在。"
  },
  "이미 종료된 이벤트입니다.": {
   "en": "This event has already ended.",
   "es": "Este evento ya ha finalizado.",
   "ja": "既に終了したイベントです。",
   "zh": "此事件已结束。"
  },
  "이미 진행 중인 A/B 실험이 있습니다.": {
   "en": "An A/B experiment is already in progress.",
   "es": "Ya hay un experimento A/B en curso.",
   "ja": "既に進行中のA/B実験があります。",
   "zh": "已有 A/B 实验正在进行。"
  },
  "이미 현재 지침과 같은 버전입니다.": {
   "en": "This is the same version as the current guideline.",
   "es": "Es la misma versión que la directriz actual.",
   "ja": "既に現在の指針と同じバージョンです。",
   "zh": "这与当前指南的版本相同。"
  },
  "이미지 저장이 끝난 사용자 템플릿만 시작점으로 고를 수 있습니다.": {
   "en": "Only user templates whose image has finished saving can be selected as a starting point.",
   "es": "Solo se pueden elegir como punto de partida las plantillas de usuario cuya imagen ya se haya guardado.",
   "ja": "イメージの保存が完了したユーザーテンプレートのみ開始点として選択できます。",
   "zh": "只能选择镜像已保存完成的用户模板作为起点。"
  },
  "이벤트를 찾을 수 없습니다.": {
   "en": "Event not found.",
   "es": "No se encontró el evento.",
   "ja": "イベントが見つかりません。",
   "zh": "找不到事件。"
  },
  "이용이 정지된 계정입니다.": {
   "en": "This account has been suspended.",
   "es": "Esta cuenta está suspendida.",
   "ja": "利用が停止されているアカウントです。",
   "zh": "该账号已被停用。"
  },
  "이용할 수 없는 계정입니다. 다시 로그인해 주세요.": {
   "en": "This account is unavailable. Please sign in again.",
   "es": "Esta cuenta no está disponible. Inicie sesión de nuevo.",
   "ja": "利用できないアカウントです。もう一度ログインしてください。",
   "zh": "该账号不可用。请重新登录。"
  },
  "이전 Pod 가 아직 종료되는 중입니다 — 잠시 뒤 다시 시작하세요.": {
   "en": "The previous Pod is still terminating. Start again in a moment.",
   "es": "El Pod anterior aún se está terminando. Vuelva a iniciar dentro de un momento.",
   "ja": "以前のPodがまだ終了中です。しばらくしてからもう一度開始してください。",
   "zh": "之前的 Pod 仍在终止中。请稍后再启动。"
  },
  "익명 토큰을 받지 못했습니다": {
   "en": "An anonymous token was not received",
   "es": "No se recibió el token anónimo",
   "ja": "匿名トークンを受け取れませんでした",
   "zh": "未收到匿名令牌"
  },
  "인가 코드가 만료되었거나 이미 사용되었습니다.": {
   "en": "The authorization code has expired or has already been used.",
   "es": "El código de autorización ha caducado o ya se ha utilizado.",
   "ja": "認可コードの有効期限が切れているか、既に使用されています。",
   "zh": "授权码已过期或已被使用。"
  },
  "인가 코드가 올바르지 않습니다.": {
   "en": "The authorization code is invalid.",
   "es": "El código de autorización no es válido.",
   "ja": "認可コードが正しくありません。",
   "zh": "授权码无效。"
  },
  "인증 서버 응답에 토큰이 없습니다.": {
   "en": "The authentication server response has no token.",
   "es": "La respuesta del servidor de autenticación no contiene token.",
   "ja": "認証サーバーの応答にトークンがありません。",
   "zh": "认证服务器的响应中没有令牌。"
  },
  "인증이 필요합니다.": {
   "en": "Authentication is required.",
   "es": "Se requiere autenticación.",
   "ja": "認証が必要です。",
   "zh": "需要身份验证。"
  },
  "임베딩 서빙 주소를 정할 수 없습니다(MODEL_SERVING_URL·서빙 id 확인).": {
   "en": "Cannot determine the embedding serving address (check MODEL_SERVING_URL and the serving id).",
   "es": "No se puede determinar la dirección del serving de embeddings (compruebe MODEL_SERVING_URL y el id del serving).",
   "ja": "埋め込みサービングのアドレスを決定できません(MODEL_SERVING_URLとサービングidを確認してください)。",
   "zh": "无法确定嵌入服务地址(请检查 MODEL_SERVING_URL 和服务 id)。"
  },
  "임베딩 서빙이 올바른 embeddings 배열을 주지 않았습니다.": {
   "en": "The embedding serving did not return a valid embeddings array.",
   "es": "El serving de embeddings no devolvió un array embeddings válido.",
   "ja": "埋め込みサービングが正しいembeddings配列を返しませんでした。",
   "zh": "嵌入服务未返回有效的 embeddings 数组。"
  },
  "입력 항목은 만든 사람이나 데이터셋 관리자만 고칠 수 있습니다.": {
   "en": "Input items can only be edited by the creator or a dataset administrator.",
   "es": "Los elementos de entrada solo pueden ser editados por su creador o por un administrador del conjunto de datos.",
   "ja": "入力項目は作成者またはデータセット管理者のみ編集できます。",
   "zh": "输入项只能由创建者或数据集管理员修改。"
  },
  "입력 항목은 만든 사람이나 데이터셋 관리자만 지울 수 있습니다.": {
   "en": "Input items can only be deleted by the creator or a dataset administrator.",
   "es": "Los elementos de entrada solo pueden ser eliminados por su creador o por un administrador del conjunto de datos.",
   "ja": "入力項目は作成者またはデータセット管理者のみ削除できます。",
   "zh": "输入项只能由创建者或数据集管理员删除。"
  },
  "입력 항목을 찾을 수 없습니다.": {
   "en": "Input item not found.",
   "es": "No se encontró el elemento de entrada.",
   "ja": "入力項目が見つかりません。",
   "zh": "找不到输入项。"
  },
  "자격 증명이 거부되었습니다 — 액세스/시크릿 키를 확인하세요.": {
   "en": "The credentials were rejected. Check the access/secret keys.",
   "es": "Se rechazaron las credenciales. Compruebe las claves de acceso y secreta.",
   "ja": "認証情報が拒否されました。アクセスキー/シークレットキーを確認してください。",
   "zh": "凭据被拒绝。请检查访问密钥/私有密钥。"
  },
  "자격이 거부되었습니다.": {
   "en": "The credentials were rejected.",
   "es": "Se rechazaron las credenciales.",
   "ja": "資格が拒否されました。",
   "zh": "凭据被拒绝。"
  },
  "자기 자신으로는 대리 접속할 수 없습니다.": {
   "en": "You cannot impersonate yourself.",
   "es": "No puede acceder en nombre de usted mismo.",
   "ja": "自分自身で代理接続することはできません。",
   "zh": "无法代理访问自己。"
  },
  "자기 자신을 대체 서빙으로 지정할 수 없습니다.": {
   "en": "A serving cannot be set as its own fallback serving.",
   "es": "Un serving no puede designarse a sí mismo como serving alternativo.",
   "ja": "自分自身を代替サービングに指定することはできません。",
   "zh": "不能将自身指定为备用服务。"
  },
  "자기 자신을 하위 에이전트로 둘 수 없습니다.": {
   "en": "An agent cannot be its own sub-agent.",
   "es": "Un agente no puede ser su propio subagente.",
   "ja": "自分自身をサブエージェントにすることはできません。",
   "zh": "智能体不能将自身设为子智能体。"
  },
  "자동으로 고칠 수 있는 항목이 없습니다 — 모두 수동 처리가 필요합니다.": {
   "en": "There are no items that can be fixed automatically. All require manual handling.",
   "es": "No hay elementos que se puedan corregir automáticamente. Todos requieren intervención manual.",
   "ja": "自動で修正できる項目がありません。すべて手動での対応が必要です。",
   "zh": "没有可自动修复的项目,全部需要手动处理。"
  },
  "자신이 관리자가 아닌 프로젝트도 수정·삭제하고 멤버·쿼터를 관리할 수 있다.": {
   "en": "Can edit and delete projects where you are not an administrator, and manage members and quotas.",
   "es": "Puede modificar y eliminar proyectos de los que no es administrador, y gestionar miembros y cuotas.",
   "ja": "自分が管理者でないプロジェクトも編集・削除でき、メンバー・クォータを管理できます。",
   "zh": "可以修改和删除自己不是管理员的项目,并管理成员和配额。"
  },
  "작업 공간 실행이 이 환경에서는 비활성화되어 있습니다.": {
   "en": "Workspace execution is disabled in this environment.",
   "es": "La ejecución de espacios de trabajo está desactivada en este entorno.",
   "ja": "ワークスペースの実行はこの環境では無効になっています。",
   "zh": "此环境已禁用工作区执行。"
  },
  "작업 공간 컨테이너에 접속하지 못했습니다.": {
   "en": "Could not connect to the workspace container.",
   "es": "No se pudo conectar con el contenedor del espacio de trabajo.",
   "ja": "ワークスペースコンテナーに接続できませんでした。",
   "zh": "无法连接到工作区容器。"
  },
  "작업 공간의 네임스페이스는 생성 후 바꿀 수 없습니다.": {
   "en": "The namespace of a workspace cannot be changed after creation.",
   "es": "El espacio de nombres de un espacio de trabajo no se puede cambiar después de su creación.",
   "ja": "ワークスペースのネームスペースは作成後に変更できません。",
   "zh": "工作区的命名空间创建后无法更改。"
  },
  "작업 공간의 클러스터는 생성 후 바꿀 수 없습니다 — 같은 클러스터의 리소스 카탈로그만 고를 수 있습니다.": {
   "en": "The cluster of a workspace cannot be changed after creation. Only resource catalogs in the same cluster can be selected.",
   "es": "El clúster de un espacio de trabajo no se puede cambiar después de su creación. Solo se pueden elegir catálogos de recursos del mismo clúster.",
   "ja": "ワークスペースのクラスターは作成後に変更できません。同じクラスターのリソースカタログのみ選択できます。",
   "zh": "工作区的集群创建后无法更改。只能选择同一集群的资源目录。"
  },
  "작업 폴더에 파일이 없습니다.": {
   "en": "There are no files in the working folder.",
   "es": "No hay archivos en la carpeta de trabajo.",
   "ja": "作業フォルダーにファイルがありません。",
   "zh": "工作文件夹中没有文件。"
  },
  "작업을 찾을 수 없습니다.": {
   "en": "Job not found.",
   "es": "No se encontró el trabajo.",
   "ja": "ジョブが見つかりません。",
   "zh": "找不到作业。"
  },
  "작업형 에이전트가 개발 프로젝트 저장소 위에서 직접 쓰는 도구를 파이썬 함수로 만드는 템플릿입니다. HTTP 서버 없이 실행 Pod 안에서 불리고, 결과는 실행 브랜치의 PR 로 올라옵니다. 등록은 관리자가 도구 관리에서 합니다.": {
   "en": "A template that turns the tools a job-type agent uses directly on the development project repository into Python functions. They are called inside the run Pod without an HTTP server, and results are submitted as a PR on the run branch. Administrators register it in Tool Management.",
   "es": "Plantilla para crear como funciones de Python las herramientas que un agente de tipo trabajo usa directamente sobre el repositorio del proyecto de desarrollo. Se invocan dentro del Pod de ejecución sin servidor HTTP y los resultados se envían como un PR de la rama de ejecución. El administrador lo registra en la gestión de herramientas.",
   "ja": "ジョブ型エージェントが開発プロジェクトのリポジトリ上で直接使うツールをPython関数として作成するテンプレートです。HTTPサーバーなしで実行Pod内から呼び出され、結果は実行ブランチのPRとして提出されます。登録は管理者がツール管理で行います。",
   "zh": "用于将任务型智能体直接在开发项目仓库上使用的工具编写为 Python 函数的模板。它无需 HTTP 服务器,在运行 Pod 内被调用,结果以运行分支的 PR 形式提交。由管理员在工具管理中注册。"
  },
  "작업형 에이전트에서만 디버그 세션을 열 수 있습니다.": {
   "en": "Debug sessions can only be opened for job-type agents.",
   "es": "Las sesiones de depuración solo se pueden abrir en agentes de tipo trabajo.",
   "ja": "デバッグセッションはジョブ型エージェントでのみ開けます。",
   "zh": "只有任务型智能体才能打开调试会话。"
  },
  "작업형 에이전트에서만 실행을 시작할 수 있습니다.": {
   "en": "Runs can only be started for job-type agents.",
   "es": "Las ejecuciones solo se pueden iniciar en agentes de tipo trabajo.",
   "ja": "実行はジョブ型エージェントでのみ開始できます。",
   "zh": "只有任务型智能体才能启动运行。"
  },
  "잘못된 파일 경로입니다.": {
   "en": "Invalid file path.",
   "es": "Ruta de archivo no válida.",
   "ja": "ファイルパスが正しくありません。",
   "zh": "文件路径无效。"
  },
  "재계산 기간은 400일 이하여야 합니다.": {
   "en": "The recalculation period must be 400 days or less.",
   "es": "El período de recálculo debe ser de 400 días como máximo.",
   "ja": "再計算期間は400日以内である必要があります。",
   "zh": "重新计算的期间不得超过 400 天。"
  },
  "재시작하지 못한 서비스가 있습니다: ": {
   "en": "Some services could not be restarted: ",
   "es": "Algunos servicios no se pudieron reiniciar: ",
   "ja": "再起動できなかったサービスがあります: ",
   "zh": "有服务未能重启: "
  },
  "저장된 API 키를 복호화할 수 없습니다.": {
   "en": "The stored API key cannot be decrypted.",
   "es": "No se puede descifrar la clave de API almacenada.",
   "ja": "保存されたAPIキーを復号できません。",
   "zh": "无法解密已保存的 API 密钥。"
  },
  "저장된 시크릿 키가 비어 있습니다 — 다시 입력하세요.": {
   "en": "The stored secret key is empty. Please enter it again.",
   "es": "La clave secreta almacenada está vacía. Introdúzcala de nuevo.",
   "ja": "保存されたシークレットキーが空です。もう一度入力してください。",
   "zh": "已保存的密钥为空。请重新输入。"
  },
  "저장된 시크릿 키가 없습니다 — 다시 입력하세요.": {
   "en": "There is no stored secret key. Please enter it again.",
   "es": "No hay clave secreta almacenada. Introdúzcala de nuevo.",
   "ja": "保存されたシークレットキーがありません。もう一度入力してください。",
   "zh": "没有已保存的密钥。请重新输入。"
  },
  "저장소 URL 은 http(s):// 로 시작해야 합니다.": {
   "en": "The repository URL must start with http(s)://.",
   "es": "La URL del repositorio debe comenzar con http(s)://.",
   "ja": "リポジトリURLはhttp(s)://で始まる必要があります。",
   "zh": "仓库 URL 必须以 http(s):// 开头。"
  },
  "저장소 목록 응답을 해석할 수 없습니다.": {
   "en": "Cannot parse the repository list response.",
   "es": "No se puede interpretar la respuesta de la lista de repositorios.",
   "ja": "リポジトリ一覧の応答を解析できません。",
   "zh": "无法解析仓库列表响应。"
  },
  "저장소 아카이브를 찾을 수 없습니다.": {
   "en": "Repository archive not found.",
   "es": "No se encontró el archivo del repositorio.",
   "ja": "リポジトリのアーカイブが見つかりません。",
   "zh": "找不到仓库归档。"
  },
  "저장소 안 파일 경로가 필요합니다.": {
   "en": "A file path within the repository is required.",
   "es": "Se requiere una ruta de archivo dentro del repositorio.",
   "ja": "リポジトリ内のファイルパスが必要です。",
   "zh": "需要仓库内的文件路径。"
  },
  "저장소 정의 반영": {
   "en": "Apply repository definition",
   "es": "Aplicar la definición del repositorio",
   "ja": "リポジトリ定義を反映",
   "zh": "应用仓库定义"
  },
  "저장소에 커밋이 없습니다.": {
   "en": "The repository has no commits.",
   "es": "El repositorio no tiene confirmaciones (commits).",
   "ja": "リポジトリにコミットがありません。",
   "zh": "仓库中没有提交。"
  },
  "저장소에서 찾을 수 없습니다.": {
   "en": "Not found in the repository.",
   "es": "No se encontró en el repositorio.",
   "ja": "リポジトリで見つかりません。",
   "zh": "在仓库中找不到。"
  },
  "저장소에서 파일을 찾을 수 없습니다(경로/브랜치 확인).": {
   "en": "File not found in the repository (check the path/branch).",
   "es": "No se encontró el archivo en el repositorio (compruebe la ruta y la rama).",
   "ja": "リポジトリでファイルが見つかりません(パス/ブランチを確認してください)。",
   "zh": "在仓库中找不到文件(请检查路径/分支)。"
  },
  "적용 시작은 바꾸려는 단가의 적용 시작보다 뒤여야 합니다.": {
   "en": "The effective start date must be later than the effective start date of the price being changed.",
   "es": "La fecha de inicio de vigencia debe ser posterior a la fecha de inicio de vigencia de la tarifa que se va a cambiar.",
   "ja": "適用開始日は、変更する単価の適用開始日より後である必要があります。",
   "zh": "生效开始日期必须晚于要更改的单价的生效开始日期。"
  },
  "적용된 CI 가 없어 빌드를 실행할 수 없습니다.": {
   "en": "No CI is applied, so the build cannot be run.",
   "es": "No hay ningún CI aplicado, por lo que no se puede ejecutar la compilación.",
   "ja": "適用されたCIがないため、ビルドを実行できません。",
   "zh": "未应用 CI,无法运行构建。"
  },
  "적용된 CI 가 없어 워크플로를 수정할 수 없습니다.": {
   "en": "No CI is applied, so the workflow cannot be modified.",
   "es": "No hay ningún CI aplicado, por lo que no se puede modificar el flujo de trabajo.",
   "ja": "適用されたCIがないため、ワークフローを編集できません。",
   "zh": "未应用 CI,无法修改工作流。"
  },
  "적용된 CI 가 없어 패치 브랜치를 빌드하지 않았습니다.": {
   "en": "No CI is applied, so the patch branch was not built.",
   "es": "No hay ningún CI aplicado, por lo que no se compiló la rama de parche.",
   "ja": "適用されたCIがないため、パッチブランチをビルドしませんでした。",
   "zh": "未应用 CI,因此未构建补丁分支。"
  },
  "적용은 데이터셋 관리자·소유자 또는 항목을 만든 사람만 할 수 있습니다.": {
   "en": "Applying can only be done by dataset administrators, owners, or the person who created the item.",
   "es": "Solo los administradores o propietarios del conjunto de datos, o quien creó el elemento, pueden aplicarlo.",
   "ja": "適用はデータセット管理者・所有者、または項目の作成者のみ実行できます。",
   "zh": "只有数据集管理员、所有者或项目创建者才能执行应用。"
  },
  "전역 정책은 관리자만 바꿀 수 있습니다.": {
   "en": "Global policies can only be changed by administrators.",
   "es": "Las políticas globales solo pueden ser modificadas por administradores.",
   "ja": "グローバルポリシーは管理者のみ変更できます。",
   "zh": "全局策略只能由管理员更改。"
  },
  "전체 목록은 관리자만 볼 수 있습니다.": {
   "en": "The full list can only be viewed by administrators.",
   "es": "La lista completa solo pueden verla los administradores.",
   "ja": "全体一覧は管理者のみ参照できます。",
   "zh": "完整列表仅管理员可查看。"
  },
  "전체 정책 목록은 관리자만 볼 수 있습니다.": {
   "en": "The full policy list can only be viewed by administrators.",
   "es": "La lista completa de políticas solo pueden verla los administradores.",
   "ja": "全体ポリシー一覧は管理者のみ参照できます。",
   "zh": "完整策略列表仅管理员可查看。"
  },
  "전체 통계 정산서는 관리자 또는 전체 조회 권한자만 받을 수 있습니다.": {
   "en": "The overall statistics statement can only be obtained by administrators or users with view-all permission.",
   "es": "El extracto de estadísticas globales solo puede obtenerlo un administrador o un usuario con permiso de consulta global.",
   "ja": "全体統計の精算書は、管理者または全体参照権限者のみ取得できます。",
   "zh": "整体统计结算单仅管理员或拥有全部查看权限的用户可获取。"
  },
  "점검 작업을 찾을 수 없습니다.": {
   "en": "Inspection job not found.",
   "es": "No se encontró el trabajo de inspección.",
   "ja": "点検ジョブが見つかりません。",
   "zh": "找不到检查作业。"
  },
  "접근 정책에 없더라도 제한(restricted) 데이터셋을 목록에서 보고 읽을 수 있다.": {
   "en": "Can view and read restricted datasets in the list even if they are not in the access policy.",
   "es": "Puede ver en la lista y leer los conjuntos de datos restringidos (restricted) aunque no figuren en la política de acceso.",
   "ja": "アクセスポリシーになくても、制限(restricted)データセットを一覧で表示し読み取れます。",
   "zh": "即使不在访问策略中,也可以在列表中查看并读取受限(restricted)数据集。"
  },
  "정답(relevantChunkIds 또는 relevantDocumentIds)이 하나 이상 필요합니다.": {
   "en": "At least one correct answer (relevantChunkIds or relevantDocumentIds) is required.",
   "es": "Se requiere al menos una respuesta correcta (relevantChunkIds o relevantDocumentIds).",
   "ja": "正解(relevantChunkIdsまたはrelevantDocumentIds)が1つ以上必要です。",
   "zh": "至少需要一个正确答案(relevantChunkIds 或 relevantDocumentIds)。"
  },
  "정책을 찾을 수 없습니다.": {
   "en": "Policy not found.",
   "es": "No se encontró la política.",
   "ja": "ポリシーが見つかりません。",
   "zh": "找不到策略。"
  },
  "정확도 임계값은 0~1 사이여야 합니다.": {
   "en": "The accuracy threshold must be between 0 and 1.",
   "es": "El umbral de precisión debe estar entre 0 y 1.",
   "ja": "精度のしきい値は0~1の範囲である必要があります。",
   "zh": "准确率阈值必须在 0 到 1 之间。"
  },
  "제공자가 이메일을 알려 주지 않았습니다. 이메일 제공에 동의해 주세요.": {
   "en": "The provider did not supply an email address. Please consent to sharing your email.",
   "es": "El proveedor no proporcionó una dirección de correo electrónico. Acepte compartir su correo electrónico.",
   "ja": "プロバイダーからメールアドレスが提供されませんでした。メールアドレスの提供に同意してください。",
   "zh": "提供方未提供邮箱。请同意提供邮箱。"
  },
  "제공자는 google · naver · kakao 중 하나입니다.": {
   "en": "The provider must be one of google, naver, or kakao.",
   "es": "El proveedor debe ser uno de google, naver o kakao.",
   "ja": "プロバイダーはgoogle・naver・kakaoのいずれかです。",
   "zh": "提供方必须是 google、naver 或 kakao 之一。"
  },
  "존재하지 않는 Role id 가 roleIds 에 포함되어 있습니다.": {
   "en": "roleIds contains a Role id that does not exist.",
   "es": "roleIds incluye un id de Role que no existe.",
   "ja": "roleIdsに存在しないRole idが含まれています。",
   "zh": "roleIds 中包含不存在的 Role id。"
  },
  "존재하지 않는 formId 또는 lineId 입니다.": {
   "en": "The formId or lineId does not exist.",
   "es": "El formId o lineId no existe.",
   "ja": "存在しないformIdまたはlineIdです。",
   "zh": "formId 或 lineId 不存在。"
  },
  "존재하지 않는 roleId 가 포함되어 있습니다.": {
   "en": "It contains a roleId that does not exist.",
   "es": "Incluye un roleId que no existe.",
   "ja": "存在しないroleIdが含まれています。",
   "zh": "包含不存在的 roleId。"
  },
  "존재하지 않는 개발 환경 id 가 포함되어 있습니다.": {
   "en": "It contains a development environment id that does not exist.",
   "es": "Incluye un id de entorno de desarrollo que no existe.",
   "ja": "存在しない開発環境idが含まれています。",
   "zh": "包含不存在的开发环境 id。"
  },
  "존재하지 않는 양식 id 입니다.": {
   "en": "The form id does not exist.",
   "es": "El id del formulario no existe.",
   "ja": "存在しないフォームidです。",
   "zh": "表单 id 不存在。"
  },
  "종료된 샌드박스에는 볼륨을 연결할 수 없습니다.": {
   "en": "A volume cannot be attached to a terminated sandbox.",
   "es": "No se puede conectar un volumen a un sandbox terminado.",
   "ja": "終了したサンドボックスにはボリュームを接続できません。",
   "zh": "无法将卷挂载到已终止的沙箱。"
  },
  "주의": {
   "en": "Caution",
   "es": "Precaución",
   "ja": "注意",
   "zh": "注意"
  },
  "지금은 병합할 수 없는 상태입니다.": {
   "en": "It is not in a state that can be merged right now.",
   "es": "En este momento no está en un estado que permita fusionar.",
   "ja": "現在はマージできない状態です。",
   "zh": "当前处于无法合并的状态。"
  },
  "지식 베이스 또는 평가 세트가 사라졌습니다.": {
   "en": "The knowledge base or evaluation set has disappeared.",
   "es": "La base de conocimiento o el conjunto de evaluación ha desaparecido.",
   "ja": "ナレッジベースまたは評価セットがなくなりました。",
   "zh": "知识库或评估集已不存在。"
  },
  "지식 서비스가 설정되지 않았습니다.": {
   "en": "The knowledge service is not configured.",
   "es": "El servicio de conocimiento no está configurado.",
   "ja": "ナレッジサービスが設定されていません。",
   "zh": "未配置知识服务。"
  },
  "지식을 찾을 수 없습니다(HTTP 404).": {
   "en": "Knowledge not found (HTTP 404).",
   "es": "No se encontró el conocimiento (HTTP 404).",
   "ja": "ナレッジが見つかりません(HTTP 404)。",
   "zh": "找不到知识(HTTP 404)。"
  },
  "진행 중인 롤아웃에서만 가중치를 바꿀 수 있습니다.": {
   "en": "Weights can only be changed on a rollout in progress.",
   "es": "Los pesos solo se pueden cambiar en un despliegue progresivo en curso.",
   "ja": "ウェイトは進行中のロールアウトでのみ変更できます。",
   "zh": "只有进行中的滚动发布才能更改权重。"
  },
  "진행 중인 롤아웃이 있습니다 — 먼저 승격하거나 되돌리세요.": {
   "en": "A rollout is in progress. Promote or roll it back first.",
   "es": "Hay un despliegue progresivo en curso. Primero promuévalo o revíertalo.",
   "ja": "進行中のロールアウトがあります。先に昇格または元に戻してください。",
   "zh": "有进行中的滚动发布。请先晋升或回滚。"
  },
  "진행 중인 롤아웃이 있습니다 — 배포 탭에서 승격하거나 되돌린 뒤 모델을 바꾸세요.": {
   "en": "A rollout is in progress. Promote or roll it back in the Deploy tab, then change the model.",
   "es": "Hay un despliegue progresivo en curso. Promuévalo o revíertalo en la pestaña Despliegue y luego cambie el modelo.",
   "ja": "進行中のロールアウトがあります。デプロイタブで昇格または元に戻してから、モデルを変更してください。",
   "zh": "有进行中的滚动发布。请在部署选项卡中晋升或回滚后再更换模型。"
  },
  "진행 중인 롤아웃이 있어 되돌릴 수 없습니다.": {
   "en": "It cannot be rolled back because a rollout is in progress.",
   "es": "No se puede revertir porque hay un despliegue progresivo en curso.",
   "ja": "進行中のロールアウトがあるため、元に戻せません。",
   "zh": "有进行中的滚动发布,因此无法回滚。"
  },
  "진행 중인 배치는 먼저 취소하세요.": {
   "en": "Cancel the batch in progress first.",
   "es": "Primero cancele el lote en curso.",
   "ja": "進行中のバッチを先にキャンセルしてください。",
   "zh": "请先取消进行中的批次。"
  },
  "진행 중인 실행은 지울 수 없습니다.": {
   "en": "A run in progress cannot be deleted.",
   "es": "Una ejecución en curso no se puede eliminar.",
   "ja": "進行中の実行は削除できません。",
   "zh": "进行中的运行无法删除。"
  },
  "진행 중인 실행이 있어 지울 수 없습니다.": {
   "en": "It cannot be deleted because a run is in progress.",
   "es": "No se puede eliminar porque hay una ejecución en curso.",
   "ja": "進行中の実行があるため、削除できません。",
   "zh": "有进行中的运行,因此无法删除。"
  },
  "질문을 만들 청크가 없습니다(활성 문서·30자 이상 청크).": {
   "en": "There are no chunks to generate questions from (active documents, chunks of 30 characters or more).",
   "es": "No hay fragmentos a partir de los cuales generar preguntas (documentos activos, fragmentos de 30 caracteres o más).",
   "ja": "質問を生成するチャンクがありません(有効なドキュメント・30文字以上のチャンク)。",
   "zh": "没有可用于生成问题的块(有效文档、30 个字符以上的块)。"
  },
  "처리 요청을 찾을 수 없습니다.": {
   "en": "Processing request not found.",
   "es": "No se encontró la solicitud de procesamiento.",
   "ja": "処理リクエストが見つかりません。",
   "zh": "找不到处理请求。"
  },
  "첨부 목록의 fileId": {
   "en": "fileId in the attachment list",
   "es": "fileId de la lista de adjuntos",
   "ja": "添付リストのfileId",
   "zh": "附件列表中的 fileId"
  },
  "첨부 중계가 구성되지 않았습니다(AGENT_SERVICE_URL · 위임 토큰).": {
   "en": "The attachment relay is not configured (AGENT_SERVICE_URL and delegation token).",
   "es": "El relé de adjuntos no está configurado (AGENT_SERVICE_URL y token de delegación).",
   "ja": "添付ファイルの中継が構成されていません(AGENT_SERVICE_URL・委任トークン)。",
   "zh": "未配置附件中继(AGENT_SERVICE_URL、委托令牌)。"
  },
  "첨부 파일 저장소가 설정되지 않았습니다.": {
   "en": "The attachment file storage is not configured.",
   "es": "El almacenamiento de archivos adjuntos no está configurado.",
   "ja": "添付ファイルストレージが設定されていません。",
   "zh": "未配置附件文件存储。"
  },
  "첨부 파일을 찾을 수 없거나 이미 다른 질문에 붙었습니다.": {
   "en": "The attachment cannot be found or is already attached to another question.",
   "es": "No se encuentra el archivo adjunto o ya está asociado a otra pregunta.",
   "ja": "添付ファイルが見つからないか、既に別の質問に添付されています。",
   "zh": "找不到附件,或该附件已附加到其他问题。"
  },
  "체중(kg)": {
   "en": "Weight (kg)",
   "es": "Peso (kg)",
   "ja": "体重(kg)",
   "zh": "体重(kg)"
  },
  "초대받은 이메일 주소로 가입해 주세요.": {
   "en": "Please sign up with the email address you were invited with.",
   "es": "Regístrese con la dirección de correo electrónico a la que se envió la invitación.",
   "ja": "招待されたメールアドレスで登録してください。",
   "zh": "请使用受邀的邮箱地址注册。"
  },
  "초대받은 이메일로만 가입할 수 있습니다.": {
   "en": "You can only sign up with the email address you were invited with.",
   "es": "Solo puede registrarse con la dirección de correo electrónico a la que se envió la invitación.",
   "ja": "招待されたメールアドレスでのみ登録できます。",
   "zh": "只能使用受邀的邮箱地址注册。"
  },
  "최적화 작업을 찾을 수 없습니다.": {
   "en": "Optimization job not found.",
   "es": "No se encontró el trabajo de optimización.",
   "ja": "最適化ジョブが見つかりません。",
   "zh": "找不到优化作业。"
  },
  "최종 승인된(active) 사용자만 Gitea 계정을 만들 수 있습니다.": {
   "en": "Only finally approved (active) users can create a Gitea account.",
   "es": "Solo los usuarios con aprobación final (active) pueden crear una cuenta de Gitea.",
   "ja": "最終承認済み(active)のユーザーのみGiteaアカウントを作成できます。",
   "zh": "只有最终批准(active)的用户才能创建 Gitea 账号。"
  },
  "추가 권한 키는 관리자만 바꿀 수 있습니다.": {
   "en": "Additional permission keys can only be changed by administrators.",
   "es": "Las claves de permisos adicionales solo pueden ser modificadas por administradores.",
   "ja": "追加権限キーは管理者のみ変更できます。",
   "zh": "附加权限密钥只能由管理员更改。"
  },
  "추출 파이프라인(용어·개념·계층·관계·공리)의 설정을 바꾸고 실행·취소할 수 있다.": {
   "en": "Can change the settings of the extraction pipeline (terms, concepts, hierarchies, relations, axioms) and run or cancel it.",
   "es": "Puede cambiar la configuración del pipeline de extracción (términos, conceptos, jerarquías, relaciones, axiomas) y ejecutarlo o cancelarlo.",
   "ja": "抽出パイプライン(用語・概念・階層・関係・公理)の設定を変更し、実行・キャンセルできる。",
   "zh": "可以更改抽取流水线(术语、概念、层级、关系、公理)的设置,并运行或取消。"
  },
  "출력을 초기화하지 못했습니다.": {
   "en": "Failed to initialize the output.",
   "es": "No se pudo inicializar la salida.",
   "ja": "出力を初期化できませんでした。",
   "zh": "无法初始化输出。"
  },
  "출력이 너무 큽니다.": {
   "en": "The output is too large.",
   "es": "La salida es demasiado grande.",
   "ja": "出力が大きすぎます。",
   "zh": "输出过大。"
  },
  "충격 위치 추정에는 센서 노드가 4대 이상 필요합니다.": {
   "en": "Impact location estimation requires at least 4 sensor nodes.",
   "es": "La estimación de la ubicación del impacto requiere al menos 4 nodos de sensores.",
   "ja": "衝撃位置の推定にはセンサーノードが4台以上必要です。",
   "zh": "冲击位置估计至少需要 4 个传感器节点。"
  },
  "취합이 끝난 배치만 게시할 수 있습니다.": {
   "en": "Only batches that have finished aggregation can be published.",
   "es": "Solo se pueden publicar los lotes cuya agregación haya terminado.",
   "ja": "集計が完了したバッチのみ公開できます。",
   "zh": "只有已完成汇总的批次才能发布。"
  },
  "측정값을 찾을 수 없습니다(보관기간이 지났을 수 있습니다).": {
   "en": "Measurement not found (the retention period may have passed).",
   "es": "No se encontró la medición (es posible que haya pasado el período de retención).",
   "ja": "測定値が見つかりません(保管期間が過ぎた可能性があります)。",
   "zh": "找不到测量值(可能已超过保留期限)。"
  },
  "카나리 가중치는 1 이상이어야 합니다.": {
   "en": "The canary weight must be 1 or greater.",
   "es": "El peso del canary debe ser 1 o mayor.",
   "ja": "カナリアのウェイトは1以上である必要があります。",
   "zh": "金丝雀权重必须大于或等于 1。"
  },
  "카나리 가중치는 공용 입력이라 모든 canary 대상이 같아야 합니다.": {
   "en": "The canary weight is a shared input, so it must be the same for all canary targets.",
   "es": "El peso del canary es una entrada compartida, por lo que debe ser el mismo para todos los destinos canary.",
   "ja": "カナリアのウェイトは共通入力のため、すべてのcanary対象で同じである必要があります。",
   "zh": "金丝雀权重是共用输入,因此所有 canary 目标必须相同。"
  },
  "카탈로그 스키마를 읽을 수 없습니다.": {
   "en": "Cannot read the catalog schema.",
   "es": "No se puede leer el esquema del catálogo.",
   "ja": "カタログスキーマを読み取れません。",
   "zh": "无法读取目录架构。"
  },
  "카탈로그는 맞췄지만 에이전트에 잇지 못했습니다.": {
   "en": "The catalog was synchronized, but it could not be linked to the agent.",
   "es": "El catálogo se sincronizó, pero no se pudo vincular al agente.",
   "ja": "カタログは同期されましたが、エージェントに接続できませんでした。",
   "zh": "目录已同步,但未能关联到智能体。"
  },
  "커밋": {
   "en": "Commit",
   "es": "Commit",
   "ja": "コミット",
   "zh": "提交"
  },
  "커밋 해시 형식이 올바르지 않습니다.": {
   "en": "The commit hash format is invalid.",
   "es": "El formato del hash del commit no es válido.",
   "ja": "コミットハッシュの形式が正しくありません。",
   "zh": "提交哈希格式无效。"
  },
  "커밋을 기록하지 못했습니다(중복된 커밋 해시).": {
   "en": "Could not record the commit (duplicate commit hash).",
   "es": "No se pudo registrar el commit (hash de commit duplicado).",
   "ja": "コミットを記録できませんでした(コミットハッシュが重複しています)。",
   "zh": "无法记录提交(提交哈希重复)。"
  },
  "커밋하지 않은 변경이 있어 중지하면 사라집니다. 커밋·푸시하거나 force 로 중지하세요.": {
   "en": "There are uncommitted changes that will be lost if you stop. Commit and push, or stop with force.",
   "es": "Hay cambios sin confirmar que se perderán si lo detiene. Haga commit y push, o deténgalo con force.",
   "ja": "コミットされていない変更があり、停止すると失われます。コミット・プッシュするか、forceで停止してください。",
   "zh": "存在未提交的更改,停止后将会丢失。请提交并推送,或使用 force 停止。"
  },
  "컨트롤 패널 서비스 자신은 비활성할 수 없습니다.": {
   "en": "The control panel service itself cannot be deactivated.",
   "es": "El propio servicio del panel de control no se puede desactivar.",
   "ja": "コントロールパネルサービス自体は無効にできません。",
   "zh": "无法停用控制面板服务本身。"
  },
  "케이스가 없는 세트는 실행할 수 없습니다.": {
   "en": "A set with no cases cannot be run.",
   "es": "No se puede ejecutar un conjunto sin casos.",
   "ja": "ケースのないセットは実行できません。",
   "zh": "没有用例的集合无法运行。"
  },
  "클라이언트 ID 는 REST API 키입니다. 네이티브/JavaScript 키가 아닙니다.": {
   "en": "The client ID is the REST API key, not the native/JavaScript key.",
   "es": "El ID de cliente es la clave de la REST API, no la clave nativa/JavaScript.",
   "ja": "クライアント ID は REST API キーです。ネイティブ/JavaScript キーではありません。",
   "zh": "客户端 ID 是 REST API 密钥，不是原生/JavaScript 密钥。"
  },
  "클라이언트 인증 헤더가 올바르지 않습니다.": {
   "en": "The client authentication header is invalid.",
   "es": "El encabezado de autenticación del cliente no es válido.",
   "ja": "クライアント認証ヘッダーが正しくありません。",
   "zh": "客户端认证标头无效。"
  },
  "클라이언트 인증에 실패했습니다.": {
   "en": "Client authentication failed.",
   "es": "Falló la autenticación del cliente.",
   "ja": "クライアント認証に失敗しました。",
   "zh": "客户端认证失败。"
  },
  "클러스터 API 서버에 연결할 수 없습니다. 주소와 네트워크를 확인하세요.": {
   "en": "Cannot connect to the cluster API server. Check the address and network.",
   "es": "No se puede conectar con el servidor de API del clúster. Compruebe la dirección y la red.",
   "ja": "クラスターAPIサーバーに接続できません。アドレスとネットワークを確認してください。",
   "zh": "无法连接到集群 API 服务器。请检查地址和网络。"
  },
  "클러스터 관리 서비스 주소(K8S_CLUSTER_SERVICE_URL)가 설정되지 않았습니다.": {
   "en": "The cluster management service address (K8S_CLUSTER_SERVICE_URL) is not configured.",
   "es": "La dirección del servicio de gestión de clústeres (K8S_CLUSTER_SERVICE_URL) no está configurada.",
   "ja": "クラスター管理サービスのアドレス(K8S_CLUSTER_SERVICE_URL)が設定されていません。",
   "zh": "未配置集群管理服务地址(K8S_CLUSTER_SERVICE_URL)。"
  },
  "클러스터 관리 서비스 주소(K8S_CLUSTER_SERVICE_URL)가 없습니다.": {
   "en": "The cluster management service address (K8S_CLUSTER_SERVICE_URL) is missing.",
   "es": "Falta la dirección del servicio de gestión de clústeres (K8S_CLUSTER_SERVICE_URL).",
   "ja": "クラスター管理サービスのアドレス(K8S_CLUSTER_SERVICE_URL)がありません。",
   "zh": "缺少集群管理服务地址(K8S_CLUSTER_SERVICE_URL)。"
  },
  "클러스터 관리 서비스에 연결할 수 없습니다.": {
   "en": "Cannot connect to the cluster management service.",
   "es": "No se puede conectar con el servicio de gestión de clústeres.",
   "ja": "クラスター管理サービスに接続できません。",
   "zh": "无法连接到集群管理服务。"
  },
  "클러스터 노드에 root 셸(특권 디버그 파드)로 접속할 수 있다.": {
   "en": "Can connect to cluster nodes with a root shell (privileged debug Pod).",
   "es": "Puede conectarse a los nodos del clúster con una shell root (Pod de depuración privilegiado).",
   "ja": "クラスターノードにrootシェル(特権デバッグPod)で接続できます。",
   "zh": "可以通过 root shell(特权调试 Pod)连接到集群节点。"
  },
  "클러스터 밖에서는 노드 셸을 열 수 없습니다.": {
   "en": "A node shell cannot be opened outside the cluster.",
   "es": "No se puede abrir una shell de nodo fuera del clúster.",
   "ja": "クラスター外ではノードシェルを開けません。",
   "zh": "在集群外无法打开节点 shell。"
  },
  "클러스터 밖에서는 로그를 읽을 수 없습니다.": {
   "en": "Logs cannot be read outside the cluster.",
   "es": "No se pueden leer los registros fuera del clúster.",
   "ja": "クラスター外ではログを読み取れません。",
   "zh": "在集群外无法读取日志。"
  },
  "클러스터 밖에서는 시크릿 키를 읽을 수 없습니다.": {
   "en": "Secret keys cannot be read outside the cluster.",
   "es": "No se pueden leer las claves secretas fuera del clúster.",
   "ja": "クラスター外ではシークレットキーを読み取れません。",
   "zh": "在集群外无法读取密钥。"
  },
  "클러스터 밖에서는 시크릿 키를 저장할 수 없습니다.": {
   "en": "Secret keys cannot be saved outside the cluster.",
   "es": "No se pueden guardar las claves secretas fuera del clúster.",
   "ja": "クラスター外ではシークレットキーを保存できません。",
   "zh": "在集群外无法保存密钥。"
  },
  "클러스터 밖에서는 자격 증명을 보관할 수 없습니다.": {
   "en": "Credentials cannot be stored outside the cluster.",
   "es": "No se pueden almacenar las credenciales fuera del clúster.",
   "ja": "クラスター外では認証情報を保管できません。",
   "zh": "在集群外无法保管凭据。"
  },
  "클러스터 밖에서는 터미널을 열 수 없습니다.": {
   "en": "A terminal cannot be opened outside the cluster.",
   "es": "No se puede abrir una terminal fuera del clúster.",
   "ja": "クラスター外ではターミナルを開けません。",
   "zh": "在集群外无法打开终端。"
  },
  "클러스터 밖이거나 AGENT_RUNTIME_NAMESPACE 가 비어 있습니다 — 서비스 어카운트 토큰이 없습니다.": {
   "en": "Outside the cluster, or AGENT_RUNTIME_NAMESPACE is empty. There is no service account token.",
   "es": "Fuera del clúster o AGENT_RUNTIME_NAMESPACE está vacío. No hay token de cuenta de servicio.",
   "ja": "クラスター外か、AGENT_RUNTIME_NAMESPACEが空です。サービスアカウントトークンがありません。",
   "zh": "处于集群外,或 AGENT_RUNTIME_NAMESPACE 为空。没有服务账号令牌。"
  },
  "클러스터 밖이라 건너뜁니다.": {
   "en": "Skipped because it is outside the cluster.",
   "es": "Se omite porque está fuera del clúster.",
   "ja": "クラスター外のためスキップします。",
   "zh": "因处于集群外而跳过。"
  },
  "클러스터 밖입니다 — 서비스 어카운트 토큰(또는 SERVING_NAMESPACE)이 없습니다.": {
   "en": "Outside the cluster. There is no service account token (or SERVING_NAMESPACE).",
   "es": "Fuera del clúster. No hay token de cuenta de servicio (ni SERVING_NAMESPACE).",
   "ja": "クラスター外です。サービスアカウントトークン(またはSERVING_NAMESPACE)がありません。",
   "zh": "处于集群外。没有服务账号令牌(或 SERVING_NAMESPACE)。"
  },
  "클러스터 밖입니다 — 서비스 어카운트 토큰/DEPLOY_NAMESPACE 가 없습니다.": {
   "en": "Outside the cluster. There is no service account token or DEPLOY_NAMESPACE.",
   "es": "Fuera del clúster. No hay token de cuenta de servicio ni DEPLOY_NAMESPACE.",
   "ja": "クラスター外です。サービスアカウントトークン/DEPLOY_NAMESPACEがありません。",
   "zh": "处于集群外。没有服务账号令牌/DEPLOY_NAMESPACE。"
  },
  "클러스터 밖입니다 — 서비스 어카운트 토큰이 없습니다.": {
   "en": "Outside the cluster. There is no service account token.",
   "es": "Fuera del clúster. No hay token de cuenta de servicio.",
   "ja": "クラスター外です。サービスアカウントトークンがありません。",
   "zh": "处于集群外。没有服务账号令牌。"
  },
  "클러스터 인증이 거부되었습니다. kubeconfig 를 확인하세요.": {
   "en": "Cluster authentication was rejected. Check the kubeconfig.",
   "es": "Se rechazó la autenticación del clúster. Compruebe el kubeconfig.",
   "ja": "クラスター認証が拒否されました。kubeconfigを確認してください。",
   "zh": "集群认证被拒绝。请检查 kubeconfig。"
  },
  "클러스터 접속 정보 형식이 올바르지 않습니다.": {
   "en": "The cluster connection information format is invalid.",
   "es": "El formato de la información de conexión del clúster no es válido.",
   "ja": "クラスター接続情報の形式が正しくありません。",
   "zh": "集群连接信息格式无效。"
  },
  "클러스터를 등록·수정·삭제·동기화하고 쿼터·GPU 모델·StorageClass·노드(삭제·동기화·라벨·MIG 파티션)를 바꾸며, 클러스터 접속 자격 증명(kubeconfig)을 볼 수 있다.": {
   "en": "Can register, edit, delete and synchronize clusters; change quotas, GPU models, StorageClasses and nodes (delete, synchronize, labels, MIG partitions); and view cluster connection credentials (kubeconfig).",
   "es": "Puede registrar, modificar, eliminar y sincronizar clústeres; cambiar cuotas, modelos de GPU, StorageClass y nodos (eliminar, sincronizar, etiquetas, particiones MIG); y ver las credenciales de conexión al clúster (kubeconfig).",
   "ja": "クラスターの登録・編集・削除・同期、クォータ・GPUモデル・StorageClass・ノード(削除・同期・ラベル・MIGパーティション)の変更、クラスター接続の認証情報(kubeconfig)の参照ができます。",
   "zh": "可以注册、修改、删除和同步集群,更改配额、GPU 型号、StorageClass 和节点(删除、同步、标签、MIG 分区),并查看集群连接凭据(kubeconfig)。"
  },
  "클러스터의 CronJob 을 즉시 한 번 실행할 수 있다.": {
   "en": "Can run a cluster CronJob once immediately.",
   "es": "Puede ejecutar de inmediato una vez un CronJob del clúster.",
   "ja": "クラスターのCronJobを即時に1回実行できます。",
   "zh": "可以立即运行一次集群的 CronJob。"
  },
  "키(m)": {
   "en": "Height (m)",
   "es": "Altura (m)",
   "ja": "身長(m)",
   "zh": "身高(m)"
  },
  "키는 m 단위(0.5~2.5)": {
   "en": "Height in m (0.5–2.5)",
   "es": "Altura en m (0.5–2.5)",
   "ja": "身長は m 単位(0.5~2.5)",
   "zh": "身高以 m 为单位(0.5~2.5)"
  },
  "타깃 스토리지가 구성되지 않았습니다.": {
   "en": "Target storage is not configured.",
   "es": "El almacenamiento de destino no está configurado.",
   "ja": "ターゲットストレージが構成されていません。",
   "zh": "未配置目标存储。"
  },
  "터미널 세션을 시작하지 못했습니다.": {
   "en": "Could not start the terminal session.",
   "es": "No se pudo iniciar la sesión de terminal.",
   "ja": "ターミナルセッションを開始できませんでした。",
   "zh": "无法启动终端会话。"
  },
  "터미널 세션을 정리하지 못했습니다.": {
   "en": "Could not clean up the terminal session.",
   "es": "No se pudo limpiar la sesión de terminal.",
   "ja": "ターミナルセッションを整理できませんでした。",
   "zh": "无法清理终端会话。"
  },
  "터미널 의존성이 설치되지 않았습니다.": {
   "en": "Terminal dependencies are not installed.",
   "es": "Las dependencias de la terminal no están instaladas.",
   "ja": "ターミナルの依存関係がインストールされていません。",
   "zh": "未安装终端依赖项。"
  },
  "테스트 세트에 항목이 없습니다.": {
   "en": "The test set has no items.",
   "es": "El conjunto de pruebas no tiene elementos.",
   "ja": "テストセットに項目がありません。",
   "zh": "测试集中没有项目。"
  },
  "텍스트(UTF-8) 파일만 편집할 수 있습니다.": {
   "en": "Only text (UTF-8) files can be edited.",
   "es": "Solo se pueden editar archivos de texto (UTF-8).",
   "ja": "テキスト(UTF-8)ファイルのみ編集できます。",
   "zh": "只能编辑文本(UTF-8)文件。"
  },
  "토큰에 sub 클레임이 없습니다.": {
   "en": "The token has no sub claim.",
   "es": "El token no contiene la claim sub.",
   "ja": "トークンにsubクレームがありません。",
   "zh": "令牌中没有 sub 声明。"
  },
  "토큰에 이메일이 없습니다.": {
   "en": "The token has no email.",
   "es": "El token no contiene correo electrónico.",
   "ja": "トークンにメールアドレスがありません。",
   "zh": "令牌中没有邮箱。"
  },
  "토큰의 사용자와 다른 userId 는 사용할 수 없습니다.": {
   "en": "A userId different from the token's user cannot be used.",
   "es": "No se puede usar un userId distinto del usuario del token.",
   "ja": "トークンのユーザーと異なるuserIdは使用できません。",
   "zh": "不能使用与令牌用户不同的 userId。"
  },
  "토큰이 만료되었습니다.": {
   "en": "The token has expired.",
   "es": "El token ha caducado.",
   "ja": "トークンの有効期限が切れています。",
   "zh": "令牌已过期。"
  },
  "트랜잭션 검색은 관리자만 쓸 수 있습니다.": {
   "en": "Transaction search can only be used by administrators.",
   "es": "La búsqueda de transacciones solo pueden usarla los administradores.",
   "ja": "トランザクション検索は管理者のみ使用できます。",
   "zh": "事务搜索仅限管理员使用。"
  },
  "트레이스 ID 는 32자리 16진수입니다.": {
   "en": "A trace ID is a 32-digit hexadecimal number.",
   "es": "Un ID de trace es un número hexadecimal de 32 dígitos.",
   "ja": "トレースIDは32桁の16進数です。",
   "zh": "追踪 ID 是 32 位十六进制数。"
  },
  "트레이스 저장소(TEMPO_URL)가 설정되지 않았습니다.": {
   "en": "The trace store (TEMPO_URL) is not configured.",
   "es": "El almacén de traces (TEMPO_URL) no está configurado.",
   "ja": "トレースストア(TEMPO_URL)が設定されていません。",
   "zh": "未配置追踪存储(TEMPO_URL)。"
  },
  "트레이스를 찾을 수 없습니다(보존 기간이 지났거나 아직 저장되지 않았습니다).": {
   "en": "Trace not found (the retention period may have passed or it has not been stored yet).",
   "es": "No se encontró el trace (puede que haya pasado el período de retención o que aún no se haya guardado).",
   "ja": "トレースが見つかりません(保存期間が過ぎたか、まだ保存されていません)。",
   "zh": "找不到追踪记录(可能已超过保留期限或尚未保存)。"
  },
  "트리거 응답에 run id 가 없습니다.": {
   "en": "The trigger response has no run id.",
   "es": "La respuesta del disparador no contiene run id.",
   "ja": "トリガー応答にrun idがありません。",
   "zh": "触发器响应中没有 run id。"
  },
  "파라미터 key 는 대시를 제거하면 비어 있을 수 없습니다.": {
   "en": "The parameter key cannot be empty after removing dashes.",
   "es": "La key del parámetro no puede quedar vacía tras eliminar los guiones.",
   "ja": "パラメーターkeyはダッシュを除いた後に空にできません。",
   "zh": "去掉短横线后,参数 key 不能为空。"
  },
  "파라미터 value 는 문자열이어야 합니다.": {
   "en": "The parameter value must be a string.",
   "es": "El value del parámetro debe ser una cadena de texto.",
   "ja": "パラメーターvalueは文字列である必要があります。",
   "zh": "参数 value 必须是字符串。"
  },
  "파일 경로가 비어 있습니다.": {
   "en": "The file path is empty.",
   "es": "La ruta del archivo está vacía.",
   "ja": "ファイルパスが空です。",
   "zh": "文件路径为空。"
  },
  "파일 경로가 필요합니다.": {
   "en": "A file path is required.",
   "es": "Se requiere una ruta de archivo.",
   "ja": "ファイルパスが必要です。",
   "zh": "需要文件路径。"
  },
  "파일 브라우저는 클러스터 안에서만 동작합니다.": {
   "en": "The file browser only works inside the cluster.",
   "es": "El explorador de archivos solo funciona dentro del clúster.",
   "ja": "ファイルブラウザーはクラスター内でのみ動作します。",
   "zh": "文件浏览器仅在集群内可用。"
  },
  "파일 이름이 올바르지 않습니다.": {
   "en": "The file name is invalid.",
   "es": "El nombre del archivo no es válido.",
   "ja": "ファイル名が正しくありません。",
   "zh": "文件名无效。"
  },
  "파일 정보를 읽지 못했습니다.": {
   "en": "Could not read the file information.",
   "es": "No se pudo leer la información del archivo.",
   "ja": "ファイル情報を読み取れませんでした。",
   "zh": "无法读取文件信息。"
  },
  "파일 크기를 확인할 수 없습니다.": {
   "en": "Cannot determine the file size.",
   "es": "No se puede determinar el tamaño del archivo.",
   "ja": "ファイルサイズを確認できません。",
   "zh": "无法确定文件大小。"
  },
  "파일을 찾을 수 없습니다.": {
   "en": "File not found.",
   "es": "No se encontró el archivo.",
   "ja": "ファイルが見つかりません。",
   "zh": "找不到文件。"
  },
  "판(version)": {
   "en": "Edition (version)",
   "es": "Edición (version)",
   "ja": "版(version)",
   "zh": "版次(version)"
  },
  "판정 실패": {
   "en": "Judgment failed",
   "es": "Falló la evaluación",
   "ja": "判定に失敗しました",
   "zh": "判定失败"
  },
  "판정 응답이 객체가 아닙니다": {
   "en": "The judgment response is not an object",
   "es": "La respuesta de la evaluación no es un objeto",
   "ja": "判定応答がオブジェクトではありません",
   "zh": "判定响应不是对象"
  },
  "팩 에이전트 도구(kind program)는 PUT /tool-catalogs/programs/{agentId} 로만 등록합니다.": {
   "en": "Pack agent tools (kind program) can only be registered with PUT /tool-catalogs/programs/{agentId}.",
   "es": "Las herramientas de agente de paquete (kind program) solo se registran con PUT /tool-catalogs/programs/{agentId}.",
   "ja": "パックエージェントツール(kind program)はPUT /tool-catalogs/programs/{agentId}でのみ登録します。",
   "zh": "包智能体工具(kind program)只能通过 PUT /tool-catalogs/programs/{agentId} 注册。"
  },
  "팩 에이전트 도구의 정의는 PUT /tool-catalogs/programs/{agentId} 로만 바꿉니다.": {
   "en": "The definition of pack agent tools can only be changed with PUT /tool-catalogs/programs/{agentId}.",
   "es": "La definición de las herramientas de agente de paquete solo se cambia con PUT /tool-catalogs/programs/{agentId}.",
   "ja": "パックエージェントツールの定義はPUT /tool-catalogs/programs/{agentId}でのみ変更します。",
   "zh": "包智能体工具的定义只能通过 PUT /tool-catalogs/programs/{agentId} 更改。"
  },
  "팩 에이전트는 관리자만 봅니다(비공개).": {
   "en": "Pack agents are visible to administrators only (private).",
   "es": "Los agentes de paquete solo los ven los administradores (privado).",
   "ja": "パックエージェントは管理者のみ表示されます(非公開)。",
   "zh": "包智能体仅管理员可见(私有)。"
  },
  "팩 에이전트는 작업형(job)입니다.": {
   "en": "A pack agent is a job-type agent.",
   "es": "Un agente de paquete es de tipo trabajo (job).",
   "ja": "パックエージェントはジョブ型です。",
   "zh": "包智能体是任务型(job)智能体。"
  },
  "팩 에이전트의 디버그 세션은 관리자만 열 수 있습니다.": {
   "en": "Debug sessions for pack agents can only be opened by administrators.",
   "es": "Las sesiones de depuración de agentes de paquete solo pueden abrirlas los administradores.",
   "ja": "パックエージェントのデバッグセッションは管理者のみ開けます。",
   "zh": "包智能体的调试会话只能由管理员打开。"
  },
  "팩 에이전트의 빌드만 점검합니다.": {
   "en": "Only builds of pack agents are inspected.",
   "es": "Solo se inspeccionan las compilaciones de agentes de paquete.",
   "ja": "パックエージェントのビルドのみ点検します。",
   "zh": "仅检查包智能体的构建。"
  },
  "팩 이미지를 읽는 데 시간이 너무 걸립니다 — 이미지 이름 · 레지스트리를 확인하세요.": {
   "en": "Reading the pack image is taking too long. Check the image name and registry.",
   "es": "La lectura de la imagen del paquete tarda demasiado. Compruebe el nombre de la imagen y el registro.",
   "ja": "パックイメージの読み取りに時間がかかりすぎています。イメージ名とレジストリを確認してください。",
   "zh": "读取包镜像耗时过长。请检查镜像名称和镜像仓库。"
  },
  "팩 이미지를 읽을 수 없습니다 — 클러스터 안이 아닙니다.": {
   "en": "Cannot read the pack image. This is not inside the cluster.",
   "es": "No se puede leer la imagen del paquete. No se está dentro del clúster.",
   "ja": "パックイメージを読み取れません。クラスター内ではありません。",
   "zh": "无法读取包镜像。当前不在集群内。"
  },
  "팩 이미지의 에이전트 목록은 객체여야 합니다.": {
   "en": "The agent list of the pack image must be an object.",
   "es": "La lista de agentes de la imagen del paquete debe ser un objeto.",
   "ja": "パックイメージのエージェント一覧はオブジェクトである必要があります。",
   "zh": "包镜像的智能体列表必须是对象。"
  },
  "팩 이미지의 에이전트 목록이 JSON 이 아닙니다.": {
   "en": "The agent list of the pack image is not JSON.",
   "es": "La lista de agentes de la imagen del paquete no es JSON.",
   "ja": "パックイメージのエージェント一覧がJSONではありません。",
   "zh": "包镜像的智能体列表不是 JSON。"
  },
  "팩을 배포하는 중 같은 에이전트가 동시에 만들어졌습니다.": {
   "en": "The same agent was created concurrently while deploying the pack.",
   "es": "Se creó el mismo agente de forma simultánea mientras se desplegaba el paquete.",
   "ja": "パックのデプロイ中に同じエージェントが同時に作成されました。",
   "zh": "部署包时,同一个智能体被同时创建。"
  },
  "편집으로 저장할 수 있는 크기는 1MB 까지입니다.": {
   "en": "The maximum size that can be saved by editing is 1MB.",
   "es": "El tamaño máximo que se puede guardar al editar es de 1 MB.",
   "ja": "編集で保存できるサイズは1MBまでです。",
   "zh": "通过编辑保存的大小上限为 1MB。"
  },
  "편집하는 동안 파일이 변경되었습니다. 다시 불러온 뒤 수정하세요.": {
   "en": "The file changed while you were editing. Reload it and then edit.",
   "es": "El archivo cambió mientras lo editaba. Vuelva a cargarlo y luego edítelo.",
   "ja": "編集中にファイルが変更されました。再読み込みしてから編集してください。",
   "zh": "编辑期间文件已被更改。请重新加载后再修改。"
  },
  "평가 게이트를 확인할 수 없어 승격하지 않습니다.": {
   "en": "The evaluation gate cannot be verified, so it will not be promoted.",
   "es": "No se puede verificar la puerta de evaluación, por lo que no se promoverá.",
   "ja": "評価ゲートを確認できないため、昇格しません。",
   "zh": "无法确认评估关卡,因此不予晋升。"
  },
  "평가 세트에 항목이 없습니다.": {
   "en": "The evaluation set has no items.",
   "es": "El conjunto de evaluación no tiene elementos.",
   "ja": "評価セットに項目がありません。",
   "zh": "评估集中没有项目。"
  },
  "폴더가 아니라 파일 경로를 주세요.": {
   "en": "Provide a file path, not a folder.",
   "es": "Indique una ruta de archivo, no una carpeta.",
   "ja": "フォルダーではなくファイルパスを指定してください。",
   "zh": "请提供文件路径,而不是文件夹。"
  },
  "폴더는 지울 수 없습니다 — 파일 경로를 주세요.": {
   "en": "Folders cannot be deleted. Provide a file path.",
   "es": "Las carpetas no se pueden eliminar. Indique una ruta de archivo.",
   "ja": "フォルダーは削除できません。ファイルパスを指定してください。",
   "zh": "无法删除文件夹。请提供文件路径。"
  },
  "폴더를 자기 자신이나 하위 폴더로 옮길 수 없습니다.": {
   "en": "A folder cannot be moved into itself or a subfolder.",
   "es": "Una carpeta no se puede mover a sí misma ni a una subcarpeta.",
   "ja": "フォルダーを自分自身またはサブフォルダーに移動することはできません。",
   "zh": "不能将文件夹移动到其自身或子文件夹中。"
  },
  "표현형": {
   "en": "Phenotype",
   "es": "Fenotipo",
   "ja": "表現型",
   "zh": "表型"
  },
  "표현형 × 지표별 허용 범위(최소·최대)와 근거를 입력합니다. 해석 결과의 validation_tag 와 데이터셋 품질 규칙이 이 표로 판정합니다. 합의되면 상태를 agreed 로 두고 새 판으로 적용하세요.": {
   "en": "Enter the allowed range (min/max) and rationale for each phenotype × metric. The validation_tag of analysis results and dataset quality rules are judged against this table. Once agreed, set the status to agreed and apply it as a new edition.",
   "es": "Introduzca el rango permitido (mínimo/máximo) y la justificación para cada fenotipo × métrica. El validation_tag de los resultados del análisis y las reglas de calidad del conjunto de datos se evalúan con esta tabla. Una vez acordado, establezca el estado en agreed y aplíquelo como nueva edición.",
   "ja": "表現型 × 指標ごとの許容範囲(最小・最大)と根拠を入力します。解析結果の validation_tag とデータセット品質ルールはこの表で判定されます。合意したら状態を agreed にして新しい版として適用してください。",
   "zh": "输入每个表型 × 指标的允许范围(最小、最大)及依据。分析结果的 validation_tag 和数据集质量规则将依据此表判定。达成一致后，将状态设为 agreed 并作为新版本应用。"
  },
  "표현형마다 보행 속도·분당 걸음수·좌우 비대칭의 평균·표준편차와 그 출처를 입력합니다. 러너는 출처가 없는 표현형을 생성하지 않습니다. 신체 분포(키·BMI)는 표현형별로 주거나 공통값으로 둡니다.": {
   "en": "For each phenotype, enter the mean and standard deviation of gait speed, cadence and left/right asymmetry along with their source. The runner does not generate phenotypes without a source. Body distribution (height, BMI) can be given per phenotype or left as common values.",
   "es": "Para cada fenotipo, introduzca la media y la desviación estándar de la velocidad de marcha, la cadencia y la asimetría izquierda/derecha, junto con su fuente. El runner no genera fenotipos sin fuente. La distribución corporal (altura, IMC) puede indicarse por fenotipo o dejarse como valores comunes.",
   "ja": "表現型ごとに歩行速度・ケイデンス・左右非対称の平均・標準偏差とその出典を入力します。ランナーは出典のない表現型を生成しません。身体分布(身長・BMI)は表現型ごとに指定するか共通値にします。",
   "zh": "为每个表型输入步速、步频、左右不对称的平均值、标准差及其来源。运行器不会生成没有来源的表型。身体分布(身高、BMI)可按表型指定，也可使用通用值。"
  },
  "품질 규칙을 찾을 수 없습니다.": {
   "en": "Quality rule not found.",
   "es": "No se encontró la regla de calidad.",
   "ja": "品質ルールが見つかりません。",
   "zh": "找不到质量规则。"
  },
  "프로그램 팩은 관리자만 배포할 수 있습니다.": {
   "en": "Only administrators can deploy program packs.",
   "es": "Solo los administradores pueden desplegar paquetes de programas.",
   "ja": "プログラムパックは管理者のみデプロイできます。",
   "zh": "只有管理员可以部署程序包。"
  },
  "프로젝트별 에이전트 토큰 예산을 설정할 수 있다.": {
   "en": "You can set the agent token budget per project.",
   "es": "Puede establecer el presupuesto de tokens de agentes por proyecto.",
   "ja": "プロジェクトごとにエージェントのトークン予算を設定できます。",
   "zh": "可以按项目设置智能体令牌预算。"
  },
  "프로젝트에 사용 가능한 클러스터를 추가할 수 있다.": {
   "en": "You can add available clusters to a project.",
   "es": "Puede agregar clústeres disponibles a un proyecto.",
   "ja": "プロジェクトで使用可能なクラスターを追加できます。",
   "zh": "可以为项目添加可用的集群。"
  },
  "플랫폼 Gitea 저장소가 아니라 보안 패치 PR 을 만들 수 없습니다(외부 저장소).": {
   "en": "A security patch PR cannot be created because this is not a platform Gitea repository (external repository).",
   "es": "No se puede crear un PR de parche de seguridad porque no es un repositorio Gitea de la plataforma (repositorio externo).",
   "ja": "プラットフォームのGitea リポジトリではないため、セキュリティパッチのPRを作成できません(外部リポジトリ)。",
   "zh": "由于不是平台 Gitea 仓库,无法创建安全补丁 PR(外部仓库)。"
  },
  "플랫폼 Gitea 저장소가 있는 개발환경만 고를 수 있습니다(외부 저장소는 받지 않습니다).": {
   "en": "You can only select development environments that have a platform Gitea repository (external repositories are not accepted).",
   "es": "Solo puede seleccionar entornos de desarrollo que tengan un repositorio Gitea de la plataforma (no se aceptan repositorios externos).",
   "ja": "プラットフォームのGitea リポジトリがある開発環境のみ選択できます(外部リポジトリは受け付けません)。",
   "zh": "只能选择具有平台 Gitea 仓库的开发环境(不接受外部仓库)。"
  },
  "플랫폼 계정 제공자가 등록되지 않았습니다.": {
   "en": "No platform account provider is registered.",
   "es": "No hay ningún proveedor de cuentas de la plataforma registrado.",
   "ja": "プラットフォームアカウントプロバイダーが登録されていません。",
   "zh": "未注册平台账号提供方。"
  },
  "플랫폼 비밀번호를 바꾸면 곧바로 반영됩니다 — 옮겨 둔 사본이 없기 때문입니다.": {
   "en": "Changing the platform password takes effect immediately — there is no migrated copy.",
   "es": "Cambiar la contraseña de la plataforma surte efecto de inmediato, ya que no hay ninguna copia migrada.",
   "ja": "プラットフォームのパスワードを変えるとすぐに反映されます — 移したコピーがないためです。",
   "zh": "修改平台密码后立即生效 — 因为没有迁移的副本。"
  },
  "플랫폼 서비스에 연결할 수 없습니다.": {
   "en": "Unable to connect to the platform service.",
   "es": "No se puede conectar con el servicio de la plataforma.",
   "ja": "プラットフォームサービスに接続できません。",
   "zh": "无法连接到平台服务。"
  },
  "플랫폼 시크릿 항목 목록·상세·참조 위치를 조회할 수 있다.": {
   "en": "You can view the list, details, and reference locations of platform secret items.",
   "es": "Puede consultar la lista, los detalles y las ubicaciones de referencia de los elementos secretos de la plataforma.",
   "ja": "プラットフォームのシークレット項目の一覧・詳細・参照先を参照できます。",
   "zh": "可以查看平台密钥条目的列表、详情和引用位置。"
  },
  "플랫폼 전역 에이전트 정책(가드레일·제한)을 변경할 수 있다.": {
   "en": "You can change the platform-wide agent policy (guardrails and limits).",
   "es": "Puede cambiar la política global de agentes de la plataforma (barreras de protección y límites).",
   "ja": "プラットフォーム全体のエージェントポリシー(ガードレール・制限)を変更できます。",
   "zh": "可以更改平台全局智能体策略(护栏、限制)。"
  },
  "플랫폼 전체 에이전트의 가드레일 적용 현황 요약을 조회할 수 있다.": {
   "en": "You can view a summary of guardrail application status for all agents on the platform.",
   "es": "Puede consultar un resumen del estado de aplicación de las barreras de protección de todos los agentes de la plataforma.",
   "ja": "プラットフォーム全体のエージェントのガードレール適用状況の概要を参照できます。",
   "zh": "可以查看平台所有智能体的护栏应用情况摘要。"
  },
  "플랫폼이 만든 저장소가 아니어서 배포할 이미지를 찾을 수 없습니다.": {
   "en": "The image to deploy cannot be found because this is not a repository created by the platform.",
   "es": "No se encuentra la imagen que desplegar porque no es un repositorio creado por la plataforma.",
   "ja": "プラットフォームが作成したリポジトリではないため、デプロイするイメージが見つかりません。",
   "zh": "由于不是平台创建的仓库,找不到要部署的镜像。"
  },
  "플레이그라운드를 찾을 수 없습니다.": {
   "en": "Playground not found.",
   "es": "No se encontró el playground.",
   "ja": "プレイグラウンドが見つかりません。",
   "zh": "找不到 Playground。"
  },
  "피드백은 에이전트 메시지에만 남길 수 있습니다.": {
   "en": "Feedback can only be left on agent messages.",
   "es": "Solo se puede dejar comentarios en los mensajes del agente.",
   "ja": "フィードバックはエージェントのメッセージにのみ残せます。",
   "zh": "只能对智能体消息留下反馈。"
  },
  "피처 뷰가 쓰고 있는 엔티티는 지울 수 없습니다.": {
   "en": "An entity used by a feature view cannot be deleted.",
   "es": "No se puede eliminar una entidad que utiliza una vista de características.",
   "ja": "フィーチャービューが使用しているエンティティは削除できません。",
   "zh": "被特征视图使用的实体无法删除。"
  },
  "피처 뷰가 쓰고 있는 엔티티의 조인 키는 바꿀 수 없습니다 — 새 엔티티를 만드세요.": {
   "en": "The join key of an entity used by a feature view cannot be changed. Create a new entity.",
   "es": "No se puede cambiar la clave de unión de una entidad que utiliza una vista de características. Cree una nueva entidad.",
   "ja": "フィーチャービューが使用しているエンティティの結合キーは変更できません。新しいエンティティを作成してください。",
   "zh": "被特征视图使用的实体的连接键无法更改,请创建新实体。"
  },
  "피처 뷰를 찾을 수 없습니다.": {
   "en": "Feature view not found.",
   "es": "No se encontró la vista de características.",
   "ja": "フィーチャービューが見つかりません。",
   "zh": "找不到特征视图。"
  },
  "피처 서비스가 쓰고 있는 피처 뷰는 지울 수 없습니다 — 서비스에서 먼저 빼세요.": {
   "en": "A feature view used by a feature service cannot be deleted. Remove it from the service first.",
   "es": "No se puede eliminar una vista de características utilizada por un servicio de características. Quítela primero del servicio.",
   "ja": "フィーチャーサービスが使用しているフィーチャービューは削除できません。先にサービスから外してください。",
   "zh": "被特征服务使用的特征视图无法删除,请先将其从服务中移除。"
  },
  "피처 서비스를 찾을 수 없습니다.": {
   "en": "Feature service not found.",
   "es": "No se encontró el servicio de características.",
   "ja": "フィーチャーサービスが見つかりません。",
   "zh": "找不到特征服务。"
  },
  "피처 스토어 주소(FEATURE_STORE_SERVICE_URL)가 설정되지 않았습니다.": {
   "en": "The feature store address (FEATURE_STORE_SERVICE_URL) is not configured.",
   "es": "No se ha configurado la dirección del almacén de características (FEATURE_STORE_SERVICE_URL).",
   "ja": "フィーチャーストアのアドレス(FEATURE_STORE_SERVICE_URL)が設定されていません。",
   "zh": "未配置特征存储地址(FEATURE_STORE_SERVICE_URL)。"
  },
  "피처 이름이 올바르지 않습니다.": {
   "en": "The feature name is invalid.",
   "es": "El nombre de la característica no es válido.",
   "ja": "フィーチャー名が正しくありません。",
   "zh": "特征名称无效。"
  },
  "피험자 ID": {
   "en": "Subject ID",
   "es": "ID del sujeto",
   "ja": "被験者 ID",
   "zh": "受试者 ID"
  },
  "필수 포함어 모두 포함": {
   "en": "Contains all required terms",
   "es": "Contiene todos los términos obligatorios",
   "ja": "必須語をすべて含む",
   "zh": "包含所有必含词"
  },
  "하네스 파일은 AGENT.md 와 rules/ 아래만 다룹니다 — 나머지 소스는 '소스 코드' 화면에서 봅니다.": {
   "en": "Harness files only cover AGENT.md and files under rules/. View the other sources on the 'Source Code' screen.",
   "es": "Los archivos de arnés solo abarcan AGENT.md y lo que hay bajo rules/. El resto del código fuente se consulta en la pantalla 'Código fuente'.",
   "ja": "ハーネスファイルはAGENT.mdとrules/配下のみ扱います。その他のソースは「ソースコード」画面で確認してください。",
   "zh": "Harness 文件仅处理 AGENT.md 和 rules/ 下的文件,其余源码请在“源代码”页面查看。"
  },
  "하위 그룹이 있는 그룹은 지울 수 없습니다.": {
   "en": "A group that has subgroups cannot be deleted.",
   "es": "No se puede eliminar un grupo que tiene subgrupos.",
   "ja": "サブグループがあるグループは削除できません。",
   "zh": "包含子组的组无法删除。"
  },
  "하위 에이전트에게 전달할 질문·요청(필요한 맥락을 문장으로 담는다)": {
   "en": "Question or request to pass to the sub-agent (include the necessary context in sentences)",
   "es": "Pregunta o solicitud que se pasará al subagente (incluya el contexto necesario en forma de frases)",
   "ja": "サブエージェントに渡す質問・依頼(必要な文脈を文章で含めてください)",
   "zh": "要传递给子智能体的问题或请求(请用句子写明必要的上下文)"
  },
  "학습 데이터셋을 찾을 수 없습니다.": {
   "en": "Training dataset not found.",
   "es": "No se encontró el conjunto de datos de entrenamiento.",
   "ja": "学習データセットが見つかりません。",
   "zh": "找不到训练数据集。"
  },
  "학습 데이터셋이 쓰고 있는 피처 서비스는 지울 수 없습니다.": {
   "en": "A feature service used by a training dataset cannot be deleted.",
   "es": "No se puede eliminar un servicio de características utilizado por un conjunto de datos de entrenamiento.",
   "ja": "学習データセットが使用しているフィーチャーサービスは削除できません。",
   "zh": "被训练数据集使用的特征服务无法删除。"
  },
  "학습 스크립트가 지정되지 않았습니다.": {
   "en": "No training script has been specified.",
   "es": "No se ha especificado el script de entrenamiento.",
   "ja": "学習スクリプトが指定されていません。",
   "zh": "未指定训练脚本。"
  },
  "학습 잡이 이미 삭제되어 요청을 처리할 수 없습니다.": {
   "en": "The request cannot be processed because the training job has already been deleted.",
   "es": "No se puede procesar la solicitud porque el trabajo de entrenamiento ya se eliminó.",
   "ja": "学習ジョブがすでに削除されているため、リクエストを処理できません。",
   "zh": "训练作业已被删除,无法处理该请求。"
  },
  "한 번에 하나의 오브젝트만 적용할 수 있습니다.": {
   "en": "Only one object can be applied at a time.",
   "es": "Solo se puede aplicar un objeto a la vez.",
   "ja": "一度に適用できるオブジェクトは1つだけです。",
   "zh": "一次只能应用一个对象。"
  },
  "허가서를 서명할 수 없습니다.": {
   "en": "Unable to sign the permit.",
   "es": "No se puede firmar el permiso.",
   "ja": "許可証に署名できません。",
   "zh": "无法对许可证签名。"
  },
  "허용되지 않는 주소입니다.": {
   "en": "This address is not allowed.",
   "es": "Esta dirección no está permitida.",
   "ja": "許可されていないアドレスです。",
   "zh": "不允许的地址。"
  },
  "허용되지 않은 첨부 주소": {
   "en": "Attachment address not allowed",
   "es": "Dirección de adjunto no permitida",
   "ja": "許可されていない添付アドレス",
   "zh": "不允许的附件地址"
  },
  "허용되지 않은 콘솔 주소입니다.": {
   "en": "This console address is not allowed.",
   "es": "Esta dirección de consola no está permitida.",
   "ja": "許可されていないコンソールアドレスです。",
   "zh": "不允许的控制台地址。"
  },
  "현재 지침 스냅샷": {
   "en": "Current instructions snapshot",
   "es": "Instantánea de las instrucciones actuales",
   "ja": "現在の指示スナップショット",
   "zh": "当前指令快照"
  },
  "현재 지침이 비어 있어 A 변형을 만들 수 없습니다.": {
   "en": "Variant A cannot be created because the current instructions are empty.",
   "es": "No se puede crear la variante A porque las instrucciones actuales están vacías.",
   "ja": "現在の指示が空のため、A バリアントを作成できません。",
   "zh": "当前指令为空,无法创建 A 变体。"
  },
  "형상 버전을 찾을 수 없습니다.": {
   "en": "Configuration version not found.",
   "es": "No se encontró la versión de configuración.",
   "ja": "構成バージョンが見つかりません。",
   "zh": "找不到配置版本。"
  },
  "호출 기록을 찾을 수 없습니다.": {
   "en": "Invocation record not found.",
   "es": "No se encontró el registro de invocación.",
   "ja": "呼び出し記録が見つかりません。",
   "zh": "找不到调用记录。"
  },
  "호출 실패": {
   "en": "Invocation failed",
   "es": "Error en la invocación",
   "ja": "呼び出しに失敗しました",
   "zh": "调用失败"
  },
  "호출 이력을 찾을 수 없습니다.": {
   "en": "Invocation history not found.",
   "es": "No se encontró el historial de invocaciones.",
   "ja": "呼び出し履歴が見つかりません。",
   "zh": "找不到调用历史。"
  },
  "호출 주소에 호스트가 없습니다.": {
   "en": "The invocation address has no host.",
   "es": "La dirección de invocación no tiene host.",
   "ja": "呼び出しアドレスにホストがありません。",
   "zh": "调用地址中没有主机。"
  },
  "환경 변수 체크섬 키(DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET)가 설정되지 않았습니다.": {
   "en": "The environment variable checksum key (DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET) is not configured.",
   "es": "No se ha configurado la clave de suma de verificación de variables de entorno (DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET).",
   "ja": "環境変数のチェックサムキー(DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET)が設定されていません。",
   "zh": "未配置环境变量校验和密钥(DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET)。"
  },
  "환경 변수 체크섬 키(DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET)가 없습니다.": {
   "en": "The environment variable checksum key (DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET) is missing.",
   "es": "Falta la clave de suma de verificación de variables de entorno (DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET).",
   "ja": "環境変数のチェックサムキー(DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET)がありません。",
   "zh": "缺少环境变量校验和密钥(DEPLOY_ENV_CHECKSUM_KEY/JWT_SECRET)。"
  },
  "환경을 먼저 중지하세요 — 이미지는 다시 시작할 때 바뀝니다.": {
   "en": "Stop the environment first. The image changes when it is restarted.",
   "es": "Detenga primero el entorno. La imagen cambia al reiniciarlo.",
   "ja": "先に環境を停止してください。イメージは再起動時に変更されます。",
   "zh": "请先停止环境,镜像将在重新启动时更改。"
  },
  "환경이 실행 중일 때만 게시할 수 있습니다.": {
   "en": "Publishing is only possible while the environment is running.",
   "es": "Solo se puede publicar mientras el entorno está en ejecución.",
   "ja": "環境が実行中の場合のみ公開できます。",
   "zh": "仅当环境正在运行时才能发布。"
  },
  "환경이 실행 중일 때만 쓸 수 있습니다.": {
   "en": "This can only be used while the environment is running.",
   "es": "Solo se puede usar mientras el entorno está en ejecución.",
   "ja": "環境が実行中の場合のみ使用できます。",
   "zh": "仅当环境正在运行时才能使用。"
  },
  "환경이 실행 중일 때만 열 수 있습니다.": {
   "en": "This can only be opened while the environment is running.",
   "es": "Solo se puede abrir mientras el entorno está en ejecución.",
   "ja": "環境が実行中の場合のみ開けます。",
   "zh": "仅当环境正在运行时才能打开。"
  },
  "활성 키는 삭제할 수 없습니다 — 먼저 폐기하세요.": {
   "en": "An active key cannot be deleted. Revoke it first.",
   "es": "No se puede eliminar una clave activa. Revóquela primero.",
   "ja": "有効なキーは削除できません。先に無効化してください。",
   "zh": "无法删除处于活动状态的密钥,请先吊销。"
  },
  "회원 로그인에서만 도구를 연결할 수 있습니다.": {
   "en": "Tools can only be connected from a member login.",
   "es": "Las herramientas solo se pueden conectar desde un inicio de sesión de miembro.",
   "ja": "ツールはメンバーログインでのみ接続できます。",
   "zh": "只能通过会员登录连接工具。"
  },
  "회원 로그인에서만 이름을 바꿀 수 있습니다.": {
   "en": "The name can only be changed from a member login.",
   "es": "El nombre solo se puede cambiar desde un inicio de sesión de miembro.",
   "ja": "名前はメンバーログインでのみ変更できます。",
   "zh": "只能通过会员登录更改名称。"
  },
  "회원 확인 응답이 올바르지 않습니다.": {
   "en": "The member verification response is invalid.",
   "es": "La respuesta de verificación de miembro no es válida.",
   "ja": "メンバー確認のレスポンスが正しくありません。",
   "zh": "会员验证响应无效。"
  },
  "회원을 찾을 수 없습니다.": {
   "en": "Member not found.",
   "es": "No se encontró el miembro.",
   "ja": "メンバーが見つかりません。",
   "zh": "找不到会员。"
  },
  "후보 청크마다 이미 자동 생성 질문이 있습니다 — '교체'로 다시 만들거나 문서를 더 올리세요.": {
   "en": "Every candidate chunk already has an auto-generated question. Regenerate with 'Replace' or upload more documents.",
   "es": "Cada fragmento candidato ya tiene una pregunta generada automáticamente. Vuelva a crearlas con 'Reemplazar' o suba más documentos.",
   "ja": "候補チャンクごとにすでに自動生成された質問があります。「置換」で再作成するか、ドキュメントをさらにアップロードしてください。",
   "zh": "每个候选分块都已有自动生成的问题,请使用“替换”重新生成或上传更多文档。"
  },
  "훈련 실행 런타임이 이 환경에서는 비활성화되어 있습니다.": {
   "en": "The training execution runtime is disabled in this environment.",
   "es": "El runtime de ejecución de entrenamiento está deshabilitado en este entorno.",
   "ja": "トレーニング実行ランタイムはこの環境では無効化されています。",
   "zh": "此环境中已禁用训练执行运行时。"
  },
  "훈련 이력 id 가 중복되었습니다.": {
   "en": "The training history id is duplicated.",
   "es": "El id del historial de entrenamiento está duplicado.",
   "ja": "トレーニング履歴のidが重複しています。",
   "zh": "训练历史 id 重复。"
  }
 },
 "patterns": [
  {
   "en": "\"userId\" exceeds {0} characters and is truncated.",
   "es": "\"userId\" supera los {0} caracteres y se truncará.",
   "ja": "\"userId\" が {0} 文字を超えるため切り詰められます。",
   "ko": "\"userId\" 가 {0}자를 넘어 잘립니다.",
   "re": "^\"userId\"\\ 가\\ (.+?)자를\\ 넘어\\ 잘립니다\\.$",
   "zh": "\"userId\" 超过 {0} 个字符，将被截断。"
  },
  {
   "en": "Transition from '{0}' to '{1}' is not allowed. Use the dedicated endpoints for submit/cancel/approve/reject.",
   "es": "No se permite la transición de '{0}' a '{1}'. Use los endpoints dedicados para enviar/cancelar/aprobar/rechazar.",
   "ja": "'{0}'から'{1}'への遷移は許可されていません。提出/取消/承認/差し戻しには専用のエンドポイントを使用してください。",
   "ko": "'{0}' → '{1}' 전이는 허용되지 않습니다. 제출/취소/승인/반려는 전용 엔드포인트를 사용하세요.",
   "re": "^'(.+?)'\\ →\\ '(.+?)'\\ 전이는\\ 허용되지\\ 않습니다\\.\\ 제출/취소/승인/반려는\\ 전용\\ 엔드포인트를\\ 사용하세요\\.$",
   "zh": "不允许从 '{0}' 转换为 '{1}'。提交/取消/批准/驳回请使用专用端点。"
  },
  {
   "en": "'{0}' has no value.",
   "es": "'{0}' no tiene valor.",
   "ja": "'{0}'の値がありません。",
   "ko": "'{0}' 값이 없습니다.",
   "re": "^'(.+?)'\\ 값이\\ 없습니다\\.$",
   "zh": "'{0}' 没有值。"
  },
  {
   "en": "Posting to the '{0}' board requires the '{1}' permission (or the administrator {2} Role).",
   "es": "Para publicar en el tablón '{0}' se requiere el permiso '{1}' (o el Role de administrador {2}).",
   "ja": "'{0}'掲示板に投稿するには'{1}'権限(または管理者の{2} Role)が必要です。",
   "ko": "'{0}' 게시판에 글을 등록하려면 '{1}' 권한(또는 관리자 {2} Role)이 필요합니다.",
   "re": "^'(.+?)'\\ 게시판에\\ 글을\\ 등록하려면\\ '(.+?)'\\ 권한\\(또는\\ 관리자\\ (.+?)\\ Role\\)이\\ 필요합니다\\.$",
   "zh": "在 '{0}' 版块发帖需要 '{1}' 权限(或管理员 {2} Role)。"
  },
  {
   "en": "Execution tokens are not issued for the '{0}' account.",
   "es": "No se emiten tokens de ejecución para la cuenta '{0}'.",
   "ja": "'{0}'アカウントの実行トークンは発行されません。",
   "ko": "'{0}' 계정의 실행 토큰은 발급하지 않습니다.",
   "re": "^'(.+?)'\\ 계정의\\ 실행\\ 토큰은\\ 발급하지\\ 않습니다\\.$",
   "zh": "不会为 '{0}' 账号颁发执行令牌。"
  },
  {
   "en": "The '{0}' rule is enforced by platform policy and cannot be changed in the agent.",
   "es": "La regla '{0}' la impone la política de la plataforma y no se puede cambiar en el agente.",
   "ja": "'{0}'ルールはプラットフォームポリシーで強制されているため、エージェントでは変更できません。",
   "ko": "'{0}' 규칙은 플랫폼 정책이 강제하고 있어 에이전트에서 바꿀 수 없습니다.",
   "re": "^'(.+?)'\\ 규칙은\\ 플랫폼\\ 정책이\\ 강제하고\\ 있어\\ 에이전트에서\\ 바꿀\\ 수\\ 없습니다\\.$",
   "zh": "'{0}' 规则由平台策略强制执行,无法在智能体中更改。"
  },
  {
   "en": "Deployment to the '{0}' namespace is not allowed (platform/system namespace).",
   "es": "No se puede desplegar en el namespace '{0}' (namespace de plataforma o de sistema).",
   "ja": "'{0}'ネームスペースにはデプロイできません(プラットフォーム・システムネームスペース)。",
   "ko": "'{0}' 네임스페이스에는 배포할 수 없습니다(플랫폼·시스템 네임스페이스).",
   "re": "^'(.+?)'\\ 네임스페이스에는\\ 배포할\\ 수\\ 없습니다\\(플랫폼·시스템\\ 네임스페이스\\)\\.$",
   "zh": "无法部署到 '{0}' 命名空间(平台/系统命名空间)。"
  },
  {
   "en": "'{0}' must be in 'view:feature' format.",
   "es": "'{0}' debe tener el formato 'vista:característica'.",
   "ja": "'{0}'は「ビュー:フィーチャー」形式である必要があります。",
   "ko": "'{0}' 는 '뷰:피처' 형식이어야 합니다.",
   "re": "^'(.+?)'\\ 는\\ '뷰:피처'\\ 형식이어야\\ 합니다\\.$",
   "zh": "'{0}' 必须为“视图:特征”格式。"
  },
  {
   "en": "'{0}' is also in baseParams. Explore it, fix it, or keep only one.",
   "es": "'{0}' también está en baseParams. Explórelo, fíjelo o deje solo uno.",
   "ja": "'{0}'はbaseParamsにもあります。探索するか、固定するか、どちらか一方にしてください。",
   "ko": "'{0}' 는 baseParams 에도 있습니다 — 탐색하거나 고정하거나 하나만.",
   "re": "^'(.+?)'\\ 는\\ baseParams\\ 에도\\ 있습니다\\ —\\ 탐색하거나\\ 고정하거나\\ 하나만\\.$",
   "zh": "'{0}' 也存在于 baseParams 中,请选择探索、固定或只保留其一。"
  },
  {
   "en": "'{0}' cannot register a program pack (EXTERNAL_PROGRAM_PREFIXES).",
   "es": "'{0}' no puede registrar un paquete de programas (EXTERNAL_PROGRAM_PREFIXES).",
   "ja": "'{0}'ではプログラムパックを登録できません(EXTERNAL_PROGRAM_PREFIXES)。",
   "ko": "'{0}' 는 프로그램 팩을 등록할 수 없습니다(EXTERNAL_PROGRAM_PREFIXES).",
   "re": "^'(.+?)'\\ 는\\ 프로그램\\ 팩을\\ 등록할\\ 수\\ 없습니다\\(EXTERNAL_PROGRAM_PREFIXES\\)\\.$",
   "zh": "'{0}' 无法注册程序包(EXTERNAL_PROGRAM_PREFIXES)。"
  },
  {
   "en": "Cannot promote from stage '{0}' to stage '{1}'.",
   "es": "No se puede promover de la etapa '{0}' a la etapa '{1}'.",
   "ja": "'{0}'ステージから'{1}'ステージへは昇格できません。",
   "ko": "'{0}' 단계에서 '{1}' 단계로 승격할 수 없습니다.",
   "re": "^'(.+?)'\\ 단계에서\\ '(.+?)'\\ 단계로\\ 승격할\\ 수\\ 없습니다\\.$",
   "zh": "无法从 '{0}' 阶段晋升到 '{1}' 阶段。"
  },
  {
   "en": "A version in the '{0}' stage cannot be deleted. Archive it first.",
   "es": "No se puede eliminar una versión en la etapa '{0}'. Archívela (archived) primero.",
   "ja": "'{0}'ステージのバージョンは削除できません。先に廃止(archived)にしてください。",
   "ko": "'{0}' 단계의 버전은 삭제할 수 없습니다. 먼저 퇴역(archived)시키세요.",
   "re": "^'(.+?)'\\ 단계의\\ 버전은\\ 삭제할\\ 수\\ 없습니다\\.\\ 먼저\\ 퇴역\\(archived\\)시키세요\\.$",
   "zh": "处于 '{0}' 阶段的版本无法删除,请先将其归档(archived)。"
  },
  {
   "en": "Cannot cancel because the status is '{0}'.",
   "es": "No se puede cancelar porque el estado es '{0}'.",
   "ja": "'{0}'状態のためキャンセルできません。",
   "ko": "'{0}' 상태라 취소할 수 없습니다.",
   "re": "^'(.+?)'\\ 상태라\\ 취소할\\ 수\\ 없습니다\\.$",
   "zh": "当前状态为 '{0}',无法取消。"
  },
  {
   "en": "Cannot transition from status '{0}' to status '{1}'.",
   "es": "No se puede pasar del estado '{0}' al estado '{1}'.",
   "ja": "'{0}'状態から'{1}'状態へは遷移できません。",
   "ko": "'{0}' 상태에서 '{1}' 상태로 전이할 수 없습니다.",
   "re": "^'(.+?)'\\ 상태에서\\ '(.+?)'\\ 상태로\\ 전이할\\ 수\\ 없습니다\\.$",
   "zh": "无法从 '{0}' 状态转换为 '{1}' 状态。"
  },
  {
   "en": "An approval request in '{0}' status cannot be {1}.",
   "es": "Una solicitud de aprobación en estado '{0}' no se puede {1}.",
   "ja": "'{0}'状態の承認リクエストは{1}できません。",
   "ko": "'{0}' 상태의 결재 요청은 {1} 할 수 없습니다.",
   "re": "^'(.+?)'\\ 상태의\\ 결재\\ 요청은\\ (.+?)\\ 할\\ 수\\ 없습니다\\.$",
   "zh": "处于 '{0}' 状态的审批请求无法{1}。"
  },
  {
   "en": "A rollout in '{0}' status cannot be rolled back.",
   "es": "Un despliegue gradual en estado '{0}' no se puede revertir.",
   "ja": "'{0}'状態のロールアウトはロールバックできません。",
   "ko": "'{0}' 상태의 롤아웃은 되돌릴 수 없습니다.",
   "re": "^'(.+?)'\\ 상태의\\ 롤아웃은\\ 되돌릴\\ 수\\ 없습니다\\.$",
   "zh": "处于 '{0}' 状态的发布无法回滚。"
  },
  {
   "en": "A rollout in '{0}' status cannot be promoted.",
   "es": "Un despliegue gradual en estado '{0}' no se puede promover.",
   "ja": "'{0}'状態のロールアウトは昇格できません。",
   "ko": "'{0}' 상태의 롤아웃은 승격할 수 없습니다.",
   "re": "^'(.+?)'\\ 상태의\\ 롤아웃은\\ 승격할\\ 수\\ 없습니다\\.$",
   "zh": "处于 '{0}' 状态的发布无法晋升。"
  },
  {
   "en": "A promotion request in '{0}' status cannot be canceled.",
   "es": "Una solicitud de promoción en estado '{0}' no se puede cancelar.",
   "ja": "'{0}'状態の昇格リクエストはキャンセルできません。",
   "ko": "'{0}' 상태의 승격 요청은 취소할 수 없습니다.",
   "re": "^'(.+?)'\\ 상태의\\ 승격\\ 요청은\\ 취소할\\ 수\\ 없습니다\\.$",
   "zh": "处于 '{0}' 状态的晋升请求无法取消。"
  },
  {
   "en": "The model is not provided by the '{0}' service: {1}. Add it to that service's Models in ExternalAiServices under Settings Management.",
   "es": "El servicio '{0}' no ofrece este modelo: {1}. Agréguelo a los Models de ese servicio en ExternalAiServices, en la gestión de configuración.",
   "ja": "'{0}'サービスが提供していないモデルです: {1}。設定管理のExternalAiServicesで、そのサービスのModelsに追加してください。",
   "ko": "'{0}' 서비스가 제공하지 않는 모델입니다: {1} — 설정 관리의 ExternalAiServices 에서 그 서비스의 Models 에 추가하세요.",
   "re": "^'(.+?)'\\ 서비스가\\ 제공하지\\ 않는\\ 모델입니다:\\ (.+?)\\ —\\ 설정\\ 관리의\\ ExternalAiServices\\ 에서\\ 그\\ 서비스의\\ Models\\ 에\\ 추가하세요\\.$",
   "zh": "'{0}' 服务不提供该模型:{1}。请在设置管理的 ExternalAiServices 中将其添加到该服务的 Models。"
  },
  {
   "en": "The '{0}' language cannot be run in the sandbox.",
   "es": "El lenguaje '{0}' no se puede ejecutar en el sandbox.",
   "ja": "'{0}'言語はサンドボックスで実行できません。",
   "ko": "'{0}' 언어는 샌드박스에서 실행할 수 없습니다.",
   "re": "^'(.+?)'\\ 언어는\\ 샌드박스에서\\ 실행할\\ 수\\ 없습니다\\.$",
   "zh": "无法在沙箱中运行 '{0}' 语言。"
  },
  {
   "en": "Cannot transition from '{0}' to '{1}'.",
   "es": "No se puede pasar de '{0}' a '{1}'.",
   "ja": "'{0}'から'{1}'へは遷移できません。",
   "ko": "'{0}' 에서 '{1}' 로는 전이할 수 없습니다.",
   "re": "^'(.+?)'\\ 에서\\ '(.+?)'\\ 로는\\ 전이할\\ 수\\ 없습니다\\.$",
   "zh": "无法从 '{0}' 转换为 '{1}'。"
  },
  {
   "en": "'{0}' is a directory.",
   "es": "'{0}' es un directorio.",
   "ja": "'{0}'はディレクトリです。",
   "ko": "'{0}' 은 디렉터리입니다.",
   "re": "^'(.+?)'\\ 은\\ 디렉터리입니다\\.$",
   "zh": "'{0}' 是目录。"
  },
  {
   "en": "'{0}' is not a Pod of this development environment.",
   "es": "'{0}' no es un Pod de este entorno de desarrollo.",
   "ja": "'{0}'はこの開発環境のPodではありません。",
   "ko": "'{0}' 은 이 개발환경의 Pod 가 아닙니다.",
   "re": "^'(.+?)'\\ 은\\ 이\\ 개발환경의\\ Pod\\ 가\\ 아닙니다\\.$",
   "zh": "'{0}' 不是此开发环境的 Pod。"
  },
  {
   "en": "'{0}' is a pack agent of {1}. {2} is handled by that system.",
   "es": "'{0}' es un agente de paquete de {1}. {2} lo realiza ese sistema.",
   "ja": "'{0}'は{1}のパックエージェントです。{2}はそのシステムが行います。",
   "ko": "'{0}' 은(는) {1} 의 팩 에이전트입니다 — {2} 은 그 시스템이 합니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ (.+?)\\ 의\\ 팩\\ 에이전트입니다\\ —\\ (.+?)\\ 은\\ 그\\ 시스템이\\ 합니다\\.$",
   "zh": "'{0}' 是 {1} 的程序包智能体,{2} 由该系统负责。"
  },
  {
   "en": "'{0}' is a built-in type and cannot be deleted.",
   "es": "'{0}' es un tipo integrado y no se puede eliminar.",
   "ja": "'{0}'は組み込みタイプのため削除できません。",
   "ko": "'{0}' 은(는) 기본 제공 타입이라 삭제할 수 없습니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 기본\\ 제공\\ 타입이라\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "'{0}' 是内置类型,无法删除。"
  },
  {
   "en": "'{0}' is a catalog of a different kind ({1}).",
   "es": "'{0}' es un catálogo de otro tipo ({1}).",
   "ja": "'{0}'は別の種類({1})のカタログです。",
   "ko": "'{0}' 은(는) 다른 종류({1})의 카탈로그입니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 다른\\ 종류\\((.+?)\\)의\\ 카탈로그입니다\\.$",
   "zh": "'{0}' 是另一种类型({1})的目录。"
  },
  {
   "en": "'{0}' is an empty file.",
   "es": "'{0}' es un archivo vacío.",
   "ja": "'{0}'は空のファイルです。",
   "ko": "'{0}' 은(는) 빈 파일입니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 빈\\ 파일입니다\\.$",
   "zh": "'{0}' 是空文件。"
  },
  {
   "en": "'{0}' is a type that is not in the system widget catalog.",
   "es": "'{0}' es un type que no está en el catálogo de widgets del sistema.",
   "ja": "'{0}'はシステムウィジェットカタログにないtypeです。",
   "ko": "'{0}' 은(는) 시스템 위젯 카탈로그에 없는 type 입니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 시스템\\ 위젯\\ 카탈로그에\\ 없는\\ type\\ 입니다\\.$",
   "zh": "'{0}' 是系统小组件目录中不存在的 type。"
  },
  {
   "en": "'{0}' has this agent as a (possibly indirect) sub-agent, which would create a cycle.",
   "es": "'{0}' tiene a este agente como subagente (directa o indirectamente), lo que crearía un ciclo.",
   "ja": "'{0}'はこのエージェントを(間接的に)サブエージェントとして持っているため、循環になります。",
   "ko": "'{0}' 은(는) 이 에이전트를 (간접적으로) 하위 에이전트로 두고 있어 순환이 됩니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 이\\ 에이전트를\\ \\(간접적으로\\)\\ 하위\\ 에이전트로\\ 두고\\ 있어\\ 순환이\\ 됩니다\\.$",
   "zh": "'{0}' 将此智能体(间接)作为子智能体,会形成循环。"
  },
  {
   "en": "'{0}' is not a tool in this catalog.",
   "es": "'{0}' no es una herramienta de este catálogo.",
   "ja": "'{0}'はこのカタログのツールではありません。",
   "ko": "'{0}' 은(는) 이 카탈로그의 도구가 아닙니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 이\\ 카탈로그의\\ 도구가\\ 아닙니다\\.$",
   "zh": "'{0}' 不是此目录中的工具。"
  },
  {
   "en": "'{0}' created this project, so their management permission cannot be revoked.",
   "es": "'{0}' es el usuario que creó este proyecto, por lo que no se le puede quitar el permiso de administración.",
   "ja": "'{0}'はこのプロジェクトを作成したユーザーのため、管理権限を解除できません。",
   "ko": "'{0}' 은(는) 이 프로젝트를 만든 사용자라 관리 권한을 해제할 수 없습니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 이\\ 프로젝트를\\ 만든\\ 사용자라\\ 관리\\ 권한을\\ 해제할\\ 수\\ 없습니다\\.$",
   "zh": "'{0}' 是创建此项目的用户,无法取消其管理权限。"
  },
  {
   "en": "'{0}' created this project, so they cannot be removed from the members.",
   "es": "'{0}' es el usuario que creó este proyecto, por lo que no se le puede quitar de los miembros.",
   "ja": "'{0}'はこのプロジェクトを作成したユーザーのため、メンバーから削除できません。",
   "ko": "'{0}' 은(는) 이 프로젝트를 만든 사용자라 멤버에서 제거할 수 없습니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 이\\ 프로젝트를\\ 만든\\ 사용자라\\ 멤버에서\\ 제거할\\ 수\\ 없습니다\\.$",
   "zh": "'{0}' 是创建此项目的用户,无法从成员中移除。"
  },
  {
   "en": "'{0}' is a join key/timestamp and cannot be a feature.",
   "es": "'{0}' es una clave de unión/marca de tiempo y no puede ser una característica.",
   "ja": "'{0}'は結合キー/タイムスタンプのため、フィーチャーにできません。",
   "ko": "'{0}' 은(는) 조인 키/타임스탬프라 피처가 될 수 없습니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 조인\\ 키/타임스탬프라\\ 피처가\\ 될\\ 수\\ 없습니다\\.$",
   "zh": "'{0}' 是连接键/时间戳,不能作为特征。"
  },
  {
   "en": "'{0}' is the platform's default system management project and cannot be deleted.",
   "es": "'{0}' es el proyecto de administración del sistema predeterminado de la plataforma y no se puede eliminar.",
   "ja": "'{0}'はプラットフォーム既定のシステム管理プロジェクトのため削除できません。",
   "ko": "'{0}' 은(는) 플랫폼 기본 시스템 관리 프로젝트라 삭제할 수 없습니다.",
   "re": "^'(.+?)'\\ 은\\(는\\)\\ 플랫폼\\ 기본\\ 시스템\\ 관리\\ 프로젝트라\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "'{0}' 是平台默认的系统管理项目,无法删除。"
  },
  {
   "en": "Unable to parse the YAML of '{0}': {1}",
   "es": "No se puede interpretar el YAML de '{0}': {1}",
   "ja": "'{0}'のYAMLを解析できません: {1}",
   "ko": "'{0}' 의 YAML 을 해석할 수 없습니다: {1}",
   "re": "^'(.+?)'\\ 의\\ YAML\\ 을\\ 해석할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法解析 '{0}' 的 YAML:{1}"
  },
  {
   "en": "The name of '{0}' must be 1 to 200 characters.",
   "es": "El name de '{0}' debe tener entre 1 y 200 caracteres.",
   "ja": "'{0}'のnameは1~200文字である必要があります。",
   "ko": "'{0}' 의 name 은 1 ~ 200자여야 합니다.",
   "re": "^'(.+?)'\\ 의\\ name\\ 은\\ 1\\ \\~\\ 200자여야\\ 합니다\\.$",
   "zh": "'{0}' 的 name 必须为 1 到 200 个字符。"
  },
  {
   "en": "The execution repository for '{0}' is not set (EXTERNAL_WORKSPACES).",
   "es": "No se ha definido el repositorio de ejecución de '{0}' (EXTERNAL_WORKSPACES).",
   "ja": "'{0}'の実行リポジトリが設定されていません(EXTERNAL_WORKSPACES)。",
   "ko": "'{0}' 의 실행 저장소가 정해져 있지 않습니다(EXTERNAL_WORKSPACES).",
   "re": "^'(.+?)'\\ 의\\ 실행\\ 저장소가\\ 정해져\\ 있지\\ 않습니다\\(EXTERNAL_WORKSPACES\\)\\.$",
   "zh": "未设置 '{0}' 的执行仓库(EXTERNAL_WORKSPACES)。"
  },
  {
   "en": "The instructions for '{0}' are limited to {1} characters.",
   "es": "Las instrucciones de '{0}' tienen un límite de {1} caracteres.",
   "ja": "'{0}'の指示は{1}文字が上限です。",
   "ko": "'{0}' 의 지침은 {1}자 상한입니다.",
   "re": "^'(.+?)'\\ 의\\ 지침은\\ (.+?)자\\ 상한입니다\\.$",
   "zh": "'{0}' 的指令上限为 {1} 个字符。"
  },
  {
   "en": "The container image for '{0}' is not set. Choose an image in the deployment run.",
   "es": "No se ha definido la imagen de contenedor de '{0}'. Elija una imagen en la ejecución del despliegue.",
   "ja": "'{0}'のコンテナイメージが設定されていません。デプロイ実行でイメージを選択してください。",
   "ko": "'{0}' 의 컨테이너 이미지가 정해지지 않았습니다 — 배포 실행에서 이미지를 고르세요.",
   "re": "^'(.+?)'\\ 의\\ 컨테이너\\ 이미지가\\ 정해지지\\ 않았습니다\\ —\\ 배포\\ 실행에서\\ 이미지를\\ 고르세요\\.$",
   "zh": "未设置 '{0}' 的容器镜像,请在部署运行中选择镜像。"
  },
  {
   "en": "'{0}' is missing.",
   "es": "Falta '{0}'.",
   "ja": "'{0}'がありません。",
   "ko": "'{0}' 이 없습니다.",
   "re": "^'(.+?)'\\ 이\\ 없습니다\\.$",
   "zh": "缺少 '{0}'。"
  },
  {
   "en": "'{0}' exceeds the {1}MB limit.",
   "es": "'{0}' supera el límite de {1} MB.",
   "ja": "'{0}'が上限{1}MBを超えています。",
   "ko": "'{0}' 이(가) 상한 {1}MB 를 넘습니다.",
   "re": "^'(.+?)'\\ 이\\(가\\)\\ 상한\\ (.+?)MB\\ 를\\ 넘습니다\\.$",
   "zh": "'{0}' 超出 {1}MB 的上限。"
  },
  {
   "en": "An allocation type named '{1}' already exists for the '{0}' kind.",
   "es": "Ya existe un tipo de asignación llamado '{1}' para el tipo '{0}'.",
   "ja": "'{0}'の種類に名前'{1}'の割り当てタイプがすでにあります。",
   "ko": "'{0}' 종류에 이름 '{1}' 인 할당 타입이 이미 있습니다.",
   "re": "^'(.+?)'\\ 종류에\\ 이름\\ '(.+?)'\\ 인\\ 할당\\ 타입이\\ 이미\\ 있습니다\\.$",
   "zh": "'{0}' 类型下已存在名为 '{1}' 的分配类型。"
  },
  {
   "en": "Files of type '{0}' ({1}) cannot be attached. Only images (PNG · JPEG · GIF · WEBP), PDF, and text formats are allowed.",
   "es": "No se pueden adjuntar archivos de formato '{0}' ({1}). Solo se admiten imágenes (PNG · JPEG · GIF · WEBP), PDF y formatos de texto.",
   "ja": "'{0}'形式({1})は添付できません。画像(PNG・JPEG・GIF・WEBP)・PDF・テキスト系のみ使用できます。",
   "ko": "'{0}' 형식({1})은 첨부할 수 없습니다 — 이미지(PNG · JPEG · GIF · WEBP) · PDF · 텍스트 계열만 됩니다.",
   "re": "^'(.+?)'\\ 형식\\((.+?)\\)은\\ 첨부할\\ 수\\ 없습니다\\ —\\ 이미지\\(PNG\\ ·\\ JPEG\\ ·\\ GIF\\ ·\\ WEBP\\)\\ ·\\ PDF\\ ·\\ 텍스트\\ 계열만\\ 됩니다\\.$",
   "zh": "无法附加 '{0}' 格式({1})的文件,仅支持图片(PNG · JPEG · GIF · WEBP)、PDF 和文本类文件。"
  },
  {
   "en": "The '{0}' screen is already in your favorites.",
   "es": "La pantalla '{0}' ya está en favoritos.",
   "ja": "'{0}'画面はすでにお気に入りにあります。",
   "ko": "'{0}' 화면은 이미 즐겨찾기에 있습니다.",
   "re": "^'(.+?)'\\ 화면은\\ 이미\\ 즐겨찾기에\\ 있습니다\\.$",
   "zh": "'{0}' 页面已在收藏夹中。"
  },
  {
   "en": "Cannot promote because the '{0}' environment has no deployment (version) in operation.",
   "es": "No se puede promover porque el entorno '{0}' no tiene ningún despliegue (versión) en operación.",
   "ja": "'{0}'環境に運用中のデプロイ(バージョン)がないため、昇格できません。",
   "ko": "'{0}' 환경에 운영 중인 배포(버전)가 없어 승격할 수 없습니다.",
   "re": "^'(.+?)'\\ 환경에\\ 운영\\ 중인\\ 배포\\(버전\\)가\\ 없어\\ 승격할\\ 수\\ 없습니다\\.$",
   "zh": "'{0}' 环境中没有正在运行的部署(版本),无法晋升。"
  },
  {
   "en": "The namespace for the '{0}' environment is not set.",
   "es": "No se ha definido el namespace del entorno '{0}'.",
   "ja": "'{0}'環境のネームスペースが設定されていません。",
   "ko": "'{0}' 환경의 네임스페이스가 설정되지 않았습니다.",
   "re": "^'(.+?)'\\ 환경의\\ 네임스페이스가\\ 설정되지\\ 않았습니다\\.$",
   "zh": "未设置 '{0}' 环境的命名空间。"
  },
  {
   "en": "The serving namespace for the '{0}' environment is not set (SERVING_NAMESPACE_{1}).",
   "es": "No se ha definido el namespace de serving del entorno '{0}' (SERVING_NAMESPACE_{1}).",
   "ja": "'{0}'環境のサービングネームスペースが設定されていません(SERVING_NAMESPACE_{1})。",
   "ko": "'{0}' 환경의 서빙 네임스페이스가 설정되지 않았습니다(SERVING_NAMESPACE_{1}).",
   "re": "^'(.+?)'\\ 환경의\\ 서빙\\ 네임스페이스가\\ 설정되지\\ 않았습니다\\(SERVING_NAMESPACE_(.+?)\\)\\.$",
   "zh": "未设置 '{0}' 环境的服务命名空间(SERVING_NAMESPACE_{1})。"
  },
  {
   "en": "'{0}' ({1}) cannot be registered as knowledge. Only PDF and text formats are allowed.",
   "es": "'{0}' ({1}) no se puede registrar como conocimiento. Solo se admiten PDF y formatos de texto.",
   "ja": "'{0}'({1})はナレッジとして登録できません。PDF・テキスト系のみ使用できます。",
   "ko": "'{0}'({1})은 지식으로 등록할 수 없습니다 — PDF · 텍스트 계열만 됩니다.",
   "re": "^'(.+?)'\\((.+?)\\)은\\ 지식으로\\ 등록할\\ 수\\ 없습니다\\ —\\ PDF\\ ·\\ 텍스트\\ 계열만\\ 됩니다\\.$",
   "zh": "无法将 '{0}'({1})注册为知识,仅支持 PDF 和文本类文件。"
  },
  {
   "en": "A/B '{0}' winner B (v{1}) adopted",
   "es": "A/B '{0}': se adopta el ganador B (v{1})",
   "ja": "A/B '{0}' 勝者 B(v{1})を採用",
   "ko": "A/B '{0}' 승자 B(v{1}) 채택",
   "re": "^A/B\\ '(.+?)'\\ 승자\\ B\\(v(.+?)\\)\\ 채택$",
   "zh": "A/B '{0}' 采用胜出方 B(v{1})"
  },
  {
   "en": "A/B experiment '{0}' not found.",
   "es": "No se encontró el experimento A/B '{0}'.",
   "ja": "A/B実験'{0}'が見つかりません。",
   "ko": "A/B 실험 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^A/B\\ 실험\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 A/B 实验 '{0}'。"
  },
  {
   "en": "API document '{0}' not found.",
   "es": "No se encontró el documento de API '{0}'.",
   "ja": "APIドキュメント'{0}'が見つかりません。",
   "ko": "API 문서 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^API\\ 문서\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 API 文档 '{0}'。"
  },
  {
   "en": "The number of API documents cannot exceed {0}.",
   "es": "El número de documentos de API no puede superar {0}.",
   "ja": "APIドキュメントは{0}件を超えられません。",
   "ko": "API 문서는 {0}개를 넘을 수 없습니다.",
   "re": "^API\\ 문서는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "API 文档不能超过 {0} 个。"
  },
  {
   "en": "API key '{0}' not found.",
   "es": "No se encontró la clave de API '{0}'.",
   "ja": "APIキー'{0}'が見つかりません。",
   "ko": "API 키 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^API\\ 키\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 API 密钥 '{0}'。"
  },
  {
   "en": "The API key is too long (ciphertext exceeds {0} bytes).",
   "es": "La clave de API es demasiado larga (el texto cifrado supera {0} bytes).",
   "ja": "APIキーが長すぎます(暗号文が{0}バイトを超えています)。",
   "ko": "API 키가 너무 깁니다(암호문 {0}바이트 초과).",
   "re": "^API\\ 키가\\ 너무\\ 깁니다\\(암호문\\ (.+?)바이트\\ 초과\\)\\.$",
   "zh": "API 密钥过长(密文超过 {0} 字节)。"
  },
  {
   "en": "Airflow {0} {1} failed ({2}): {3}",
   "es": "Error de Airflow {0} {1} ({2}): {3}",
   "ja": "Airflow {0} {1}が失敗しました({2}): {3}",
   "ko": "Airflow {0} {1} 실패({2}): {3}",
   "re": "^Airflow\\ (.+?)\\ (.+?)\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "Airflow {0} {1} 失败({2}):{3}"
  },
  {
   "en": "Airflow {0} {1} call failed: {2}",
   "es": "Error en la llamada a Airflow {0} {1}: {2}",
   "ja": "Airflow {0} {1}の呼び出しに失敗しました: {2}",
   "ko": "Airflow {0} {1} 호출 실패: {2}",
   "re": "^Airflow\\ (.+?)\\ (.+?)\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "Airflow {0} {1} 调用失败:{2}"
  },
  {
   "en": "Failed to retrieve the Airflow task log: {0}",
   "es": "Error al consultar el registro de la tarea de Airflow: {0}",
   "ja": "Airflowタスクログの取得に失敗しました: {0}",
   "ko": "Airflow 태스크 로그 조회에 실패했습니다: {0}",
   "re": "^Airflow\\ 태스크\\ 로그\\ 조회에\\ 실패했습니다:\\ (.+?)$",
   "zh": "获取 Airflow 任务日志失败:{0}"
  },
  {
   "en": "Failed to trigger Airflow: {0}",
   "es": "Error al activar Airflow: {0}",
   "ja": "Airflowのトリガーに失敗しました: {0}",
   "ko": "Airflow 트리거에 실패했습니다: {0}",
   "re": "^Airflow\\ 트리거에\\ 실패했습니다:\\ (.+?)$",
   "zh": "触发 Airflow 失败:{0}"
  },
  {
   "en": "CI '{0}' not found.",
   "es": "No se encontró el CI '{0}'.",
   "ja": "CI'{0}'が見つかりません。",
   "ko": "CI '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^CI\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 CI '{0}'。"
  },
  {
   "en": "The CI name '{0}' already exists.",
   "es": "El nombre de CI '{0}' ya existe.",
   "ja": "CI名'{0}'はすでに存在します。",
   "ko": "CI 이름 '{0}' 은(는) 이미 존재합니다.",
   "re": "^CI\\ 이름\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "CI 名称 '{0}' 已存在。"
  },
  {
   "en": "The CI name '{0}' cannot be saved (duplicate name).",
   "es": "No se puede guardar el nombre de CI '{0}' (nombre duplicado).",
   "ja": "CI名'{0}'を保存できません(名前の重複)。",
   "ko": "CI 이름 '{0}' 을(를) 저장할 수 없습니다(이름 중복).",
   "re": "^CI\\ 이름\\ '(.+?)'\\ 을\\(를\\)\\ 저장할\\ 수\\ 없습니다\\(이름\\ 중복\\)\\.$",
   "zh": "无法保存 CI 名称 '{0}'(名称重复)。"
  },
  {
   "en": "CSV values do not match the data spec ({0} issue(s)) — row {1} {2}: {3}",
   "es": "Los valores del CSV no cumplen la especificación de datos ({0} caso(s)) — fila {1} {2}: {3}",
   "ja": "CSV の値がデータ仕様に合いません({0}件) — {1}行 {2}: {3}",
   "ko": "CSV 값이 데이터 규격에 맞지 않습니다({0}건) — {1}행 {2}: {3}",
   "re": "^CSV\\ 값이\\ 데이터\\ 규격에\\ 맞지\\ 않습니다\\((.+?)건\\)\\ —\\ (.+?)행\\ (.+?):\\ (.+?)$",
   "zh": "CSV 值不符合数据规格({0} 处)— 第 {1} 行 {2}:{3}"
  },
  {
   "en": "Failed to delete the DAG file: {0}",
   "es": "Error al eliminar el archivo DAG: {0}",
   "ja": "DAGファイルの削除に失敗しました: {0}",
   "ko": "DAG 파일 삭제 실패: {0}",
   "re": "^DAG\\ 파일\\ 삭제\\ 실패:\\ (.+?)$",
   "zh": "删除 DAG 文件失败:{0}"
  },
  {
   "en": "Failed to save the DAG file: {0}",
   "es": "Error al guardar el archivo DAG: {0}",
   "ja": "DAGファイルの保存に失敗しました: {0}",
   "ko": "DAG 파일 저장 실패: {0}",
   "re": "^DAG\\ 파일\\ 저장\\ 실패:\\ (.+?)$",
   "zh": "保存 DAG 文件失败:{0}"
  },
  {
   "en": "GPU '{0}' does not support MIG.",
   "es": "La GPU '{0}' no admite MIG.",
   "ja": "GPU'{0}'はMIGをサポートしていません。",
   "ko": "GPU '{0}' 은(는) MIG 를 지원하지 않습니다.",
   "re": "^GPU\\ '(.+?)'\\ 은\\(는\\)\\ MIG\\ 를\\ 지원하지\\ 않습니다\\.$",
   "zh": "GPU '{0}' 不支持 MIG。"
  },
  {
   "en": "GPU model '{0}' is already registered in this cluster.",
   "es": "El modelo de GPU '{0}' ya está registrado en este clúster.",
   "ja": "GPUモデル'{0}'はこのクラスターにすでに登録されています。",
   "ko": "GPU 모델 '{0}' 은(는) 이 클러스터에 이미 등록되어 있습니다.",
   "re": "^GPU\\ 모델\\ '(.+?)'\\ 은\\(는\\)\\ 이\\ 클러스터에\\ 이미\\ 등록되어\\ 있습니다\\.$",
   "zh": "GPU 型号 '{0}' 已在此集群中注册。"
  },
  {
   "en": "GPU model '{0}' not found.",
   "es": "No se encontró el modelo de GPU '{0}'.",
   "ja": "GPUモデル'{0}'が見つかりません。",
   "ko": "GPU 모델 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^GPU\\ 모델\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 GPU 型号 '{0}'。"
  },
  {
   "en": "GPU unit '{0}' not found.",
   "es": "No se encontró la unidad de GPU '{0}'.",
   "ja": "GPUユニット'{0}'が見つかりません。",
   "ko": "GPU 유닛 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^GPU\\ 유닛\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 GPU 单元 '{0}'。"
  },
  {
   "en": "The GitOps repository request failed ({0}).",
   "es": "Error en la solicitud al repositorio GitOps ({0}).",
   "ja": "GitOpsリポジトリへのリクエストが失敗しました({0})。",
   "ko": "GitOps 저장소 요청이 실패했습니다({0}).",
   "re": "^GitOps\\ 저장소\\ 요청이\\ 실패했습니다\\((.+?)\\)\\.$",
   "zh": "GitOps 仓库请求失败({0})。"
  },
  {
   "en": "Failed to connect to the GitOps repository (Gitea): {0}",
   "es": "No se pudo conectar con el repositorio GitOps (Gitea): {0}",
   "ja": "GitOpsリポジトリ(Gitea)に接続できませんでした: {0}",
   "ko": "GitOps 저장소(Gitea)에 연결하지 못했습니다: {0}",
   "re": "^GitOps\\ 저장소\\(Gitea\\)에\\ 연결하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法连接到 GitOps 仓库(Gitea):{0}"
  },
  {
   "en": "Gitea {0} {1} failed ({2}): {3}",
   "es": "Error de Gitea {0} {1} ({2}): {3}",
   "ja": "Gitea {0} {1}が失敗しました({2}): {3}",
   "ko": "Gitea {0} {1} 실패({2}): {3}",
   "re": "^Gitea\\ (.+?)\\ (.+?)\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "Gitea {0} {1} 失败({2}):{3}"
  },
  {
   "en": "Gitea {0} {1} call failed: {2}",
   "es": "Error en la llamada a Gitea {0} {1}: {2}",
   "ja": "Gitea {0} {1}の呼び出しに失敗しました: {2}",
   "ko": "Gitea {0} {1} 호출 실패: {2}",
   "re": "^Gitea\\ (.+?)\\ (.+?)\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "Gitea {0} {1} 调用失败:{2}"
  },
  {
   "en": "Gitea {0} failed ({1})",
   "es": "Error de Gitea {0} ({1})",
   "ja": "Gitea {0}が失敗しました({1})",
   "ko": "Gitea {0} 실패({1})",
   "re": "^Gitea\\ (.+?)\\ 실패\\((.+?)\\)$",
   "zh": "Gitea {0} 失败({1})"
  },
  {
   "en": "Gitea {0} call failed: {1}",
   "es": "Error en la llamada a Gitea {0}: {1}",
   "ja": "Gitea {0}の呼び出しに失敗しました: {1}",
   "ko": "Gitea {0} 호출 실패: {1}",
   "re": "^Gitea\\ (.+?)\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "Gitea {0} 调用失败:{1}"
  },
  {
   "en": "The Gitea archive request failed ({0}).",
   "es": "Error en la solicitud de archivo de Gitea ({0}).",
   "ja": "Giteaアーカイブのリクエストが失敗しました({0})。",
   "ko": "Gitea 아카이브 요청이 실패했습니다({0}).",
   "re": "^Gitea\\ 아카이브\\ 요청이\\ 실패했습니다\\((.+?)\\)\\.$",
   "zh": "Gitea 归档请求失败({0})。"
  },
  {
   "en": "Unable to connect to Gitea: {0}",
   "es": "No se puede conectar con Gitea: {0}",
   "ja": "Giteaに接続できません: {0}",
   "ko": "Gitea 에 연결할 수 없습니다: {0}",
   "re": "^Gitea\\ 에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到 Gitea:{0}"
  },
  {
   "en": "Gitea request failed ({0}): {1}",
   "es": "Error en la solicitud a Gitea ({0}): {1}",
   "ja": "Giteaへのリクエストが失敗しました({0}): {1}",
   "ko": "Gitea 요청 실패({0}): {1}",
   "re": "^Gitea\\ 요청\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "Gitea 请求失败({0}):{1}"
  },
  {
   "en": "The Gitea request failed ({0}).",
   "es": "Error en la solicitud a Gitea ({0}).",
   "ja": "Giteaへのリクエストが失敗しました({0})。",
   "ko": "Gitea 요청이 실패했습니다({0}).",
   "re": "^Gitea\\ 요청이\\ 실패했습니다\\((.+?)\\)\\.$",
   "zh": "Gitea 请求失败({0})。"
  },
  {
   "en": "Failed to issue a Gitea token: {0}",
   "es": "Error al emitir el token de Gitea: {0}",
   "ja": "Giteaトークンの発行に失敗しました: {0}",
   "ko": "Gitea 토큰 발급에 실패했습니다: {0}",
   "re": "^Gitea\\ 토큰\\ 발급에\\ 실패했습니다:\\ (.+?)$",
   "zh": "颁发 Gitea 令牌失败:{0}"
  },
  {
   "en": "Gitea call failed: {0}",
   "es": "Error en la llamada a Gitea: {0}",
   "ja": "Giteaの呼び出しに失敗しました: {0}",
   "ko": "Gitea 호출 실패: {0}",
   "re": "^Gitea\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "Gitea 调用失败:{0}"
  },
  {
   "en": "HPA '{0}' has no workload (Deployment/StatefulSet) to scale.",
   "es": "El HPA '{0}' no tiene ninguna carga de trabajo (Deployment/StatefulSet) que escalar.",
   "ja": "HPA'{0}'にスケーリング対象のワークロード(Deployment・StatefulSet)がありません。",
   "ko": "HPA '{0}' 가 조절할 워크로드(Deployment·StatefulSet)가 없습니다.",
   "re": "^HPA\\ '(.+?)'\\ 가\\ 조절할\\ 워크로드\\(Deployment·StatefulSet\\)가\\ 없습니다\\.$",
   "zh": "HPA '{0}' 没有可调节的工作负载(Deployment/StatefulSet)。"
  },
  {
   "en": "HTTP {0} — login succeeds only on 200 (failure may be either 200 + success:false or 4xx).",
   "es": "HTTP {0}: el inicio de sesión solo funciona con 200 (el fallo puede ser 200 + success:false o 4xx).",
   "ja": "HTTP {0} — ログインは 200 のときのみ成功します(失敗は 200 + success:false でも 4xx でも構いません)。",
   "ko": "HTTP {0} — 로그인은 200 일 때만 됩니다(실패는 200 + success:false 또는 4xx 모두 괜찮습니다).",
   "re": "^HTTP\\ (.+?)\\ —\\ 로그인은\\ 200\\ 일\\ 때만\\ 됩니다\\(실패는\\ 200\\ \\+\\ success:false\\ 또는\\ 4xx\\ 모두\\ 괜찮습니다\\)\\.$",
   "zh": "HTTP {0} — 仅在 200 时登录成功(失败时返回 200 + success:false 或 4xx 均可)。"
  },
  {
   "en": "HTTP {0} response: {1}",
   "es": "Respuesta HTTP {0}: {1}",
   "ja": "HTTP {0}レスポンス: {1}",
   "ko": "HTTP {0} 응답: {1}",
   "re": "^HTTP\\ (.+?)\\ 응답:\\ (.+?)$",
   "zh": "HTTP {0} 响应:{1}"
  },
  {
   "en": "HTTP connection failed: {0}",
   "es": "Error de conexión HTTP: {0}",
   "ja": "HTTP接続に失敗しました: {0}",
   "ko": "HTTP 접속 실패: {0}",
   "re": "^HTTP\\ 접속\\ 실패:\\ (.+?)$",
   "zh": "HTTP 连接失败:{0}"
  },
  {
   "en": "An IAM service token could not be obtained: {0}",
   "es": "No se pudo obtener un token de servicio de IAM: {0}",
   "ja": "IAM サービストークンを取得できませんでした: {0}",
   "ko": "IAM 서비스 토큰을 받지 못했습니다: {0}",
   "re": "^IAM\\ 서비스\\ 토큰을\\ 받지\\ 못했습니다:\\ (.+?)$",
   "zh": "未能获取 IAM 服务令牌:{0}"
  },
  {
   "en": "The ID token is invalid: {0}",
   "es": "El token de ID no es válido: {0}",
   "ja": "IDトークンが正しくありません: {0}",
   "ko": "ID 토큰이 올바르지 않습니다: {0}",
   "re": "^ID\\ 토큰이\\ 올바르지\\ 않습니다:\\ (.+?)$",
   "zh": "ID 令牌无效:{0}"
  },
  {
   "en": "IdP update failed ({0}): {1}",
   "es": "Error al actualizar el IdP ({0}): {1}",
   "ja": "IdPの更新に失敗しました({0}): {1}",
   "ko": "IdP 갱신 실패({0}): {1}",
   "re": "^IdP\\ 갱신\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "IdP 更新失败({0}):{1}"
  },
  {
   "en": "Failed to list IdPs ({0})",
   "es": "Error al consultar la lista de IdP ({0})",
   "ja": "IdP一覧の取得に失敗しました({0})",
   "ko": "IdP 목록 조회 실패({0})",
   "re": "^IdP\\ 목록\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "获取 IdP 列表失败({0})"
  },
  {
   "en": "IdP deletion failed ({0}): {1}",
   "es": "Error al eliminar el IdP ({0}): {1}",
   "ja": "IdPの削除に失敗しました({0}): {1}",
   "ko": "IdP 삭제 실패({0}): {1}",
   "re": "^IdP\\ 삭제\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "IdP 删除失败({0}):{1}"
  },
  {
   "en": "IdP creation failed ({0}): {1}",
   "es": "Error al crear el IdP ({0}): {1}",
   "ja": "IdPの作成に失敗しました({0}): {1}",
   "ko": "IdP 생성 실패({0}): {1}",
   "re": "^IdP\\ 생성\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "IdP 创建失败({0}):{1}"
  },
  {
   "en": "Failed to retrieve the IdP ({0})",
   "es": "Error al consultar el IdP ({0})",
   "ja": "IdPの取得に失敗しました({0})",
   "ko": "IdP 조회 실패({0})",
   "re": "^IdP\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "获取 IdP 失败({0})"
  },
  {
   "en": "Ingress '{0}' has no Service to route to.",
   "es": "El Ingress '{0}' no tiene ningún Service al que dirigir el tráfico.",
   "ja": "Ingress'{0}'の送信先Serviceがありません。",
   "ko": "Ingress '{0}' 가 보낼 Service 가 없습니다.",
   "re": "^Ingress\\ '(.+?)'\\ 가\\ 보낼\\ Service\\ 가\\ 없습니다\\.$",
   "zh": "Ingress '{0}' 没有可转发的 Service。"
  },
  {
   "en": "Not a JSON response: {0}",
   "es": "No es una respuesta JSON: {0}",
   "ja": "JSONレスポンスではありません: {0}",
   "ko": "JSON 응답이 아닙니다: {0}",
   "re": "^JSON\\ 응답이\\ 아닙니다:\\ (.+?)$",
   "zh": "不是 JSON 响应:{0}"
  },
  {
   "en": "Failed to retrieve JWKS ({0})",
   "es": "Error al consultar JWKS ({0})",
   "ja": "JWKSの取得に失敗しました({0})",
   "ko": "JWKS 조회 실패({0})",
   "re": "^JWKS\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "获取 JWKS 失败({0})"
  },
  {
   "en": "Kafka connection failed: {0}",
   "es": "Error de conexión con Kafka: {0}",
   "ja": "Kafka接続に失敗しました: {0}",
   "ko": "Kafka 연결 실패: {0}",
   "re": "^Kafka\\ 연결\\ 실패:\\ (.+?)$",
   "zh": "Kafka 连接失败:{0}"
  },
  {
   "en": "Failed to retrieve Kafka offsets: {0}",
   "es": "Error al consultar los offsets de Kafka: {0}",
   "ja": "Kafkaオフセットの取得に失敗しました: {0}",
   "ko": "Kafka 오프셋 조회 실패: {0}",
   "re": "^Kafka\\ 오프셋\\ 조회\\ 실패:\\ (.+?)$",
   "zh": "获取 Kafka 偏移量失败:{0}"
  },
  {
   "en": "Keycloak user update failed ({0}): {1}",
   "es": "Error al actualizar el usuario de Keycloak ({0}): {1}",
   "ja": "Keycloakユーザーの更新に失敗しました({0}): {1}",
   "ko": "Keycloak 사용자 갱신 실패({0}): {1}",
   "re": "^Keycloak\\ 사용자\\ 갱신\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "Keycloak 用户更新失败({0}):{1}"
  },
  {
   "en": "Keycloak user creation failed ({0}): {1}",
   "es": "Error al crear el usuario de Keycloak ({0}): {1}",
   "ja": "Keycloakユーザーの作成に失敗しました({0}): {1}",
   "ko": "Keycloak 사용자 생성 실패({0}): {1}",
   "re": "^Keycloak\\ 사용자\\ 생성\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "Keycloak 用户创建失败({0}):{1}"
  },
  {
   "en": "Failed to retrieve the Keycloak user ({0})",
   "es": "Error al consultar el usuario de Keycloak ({0})",
   "ja": "Keycloakユーザーの取得に失敗しました({0})",
   "ko": "Keycloak 사용자 조회 실패({0})",
   "re": "^Keycloak\\ 사용자\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "获取 Keycloak 用户失败({0})"
  },
  {
   "en": "Unable to connect to Keycloak: {0}",
   "es": "No se puede conectar con Keycloak: {0}",
   "ja": "Keycloakに接続できません: {0}",
   "ko": "Keycloak 에 연결할 수 없습니다: {0}",
   "re": "^Keycloak\\ 에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到 Keycloak:{0}"
  },
  {
   "en": "Kong Admin API call failed ({0})",
   "es": "Error en la llamada a la API de administración de Kong ({0})",
   "ja": "Kong Admin APIの呼び出しに失敗しました({0})",
   "ko": "Kong Admin API 호출 실패({0})",
   "re": "^Kong\\ Admin\\ API\\ 호출\\ 실패\\((.+?)\\)$",
   "zh": "Kong Admin API 调用失败({0})"
  },
  {
   "en": "Kong {0} {1} failed ({2}): {3}",
   "es": "Error de Kong {0} {1} ({2}): {3}",
   "ja": "Kong {0} {1}が失敗しました({2}): {3}",
   "ko": "Kong {0} {1} 실패({2}): {3}",
   "re": "^Kong\\ (.+?)\\ (.+?)\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "Kong {0} {1} 失败({2}):{3}"
  },
  {
   "en": "Kong {0} {1} call failed: {2}",
   "es": "Error en la llamada a Kong {0} {1}: {2}",
   "ja": "Kong {0} {1}の呼び出しに失敗しました: {2}",
   "ko": "Kong {0} {1} 호출 실패: {2}",
   "re": "^Kong\\ (.+?)\\ (.+?)\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "Kong {0} {1} 调用失败:{2}"
  },
  {
   "en": "Unable to connect to Label Studio: {0}",
   "es": "No se puede conectar con Label Studio: {0}",
   "ja": "Label Studioに接続できません: {0}",
   "ko": "Label Studio 에 연결할 수 없습니다: {0}",
   "re": "^Label\\ Studio\\ 에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到 Label Studio:{0}"
  },
  {
   "en": "Label Studio call failed ({0}): {1}",
   "es": "Error en la llamada a Label Studio ({0}): {1}",
   "ja": "Label Studioの呼び出しに失敗しました({0}): {1}",
   "ko": "Label Studio 호출 실패({0}): {1}",
   "re": "^Label\\ Studio\\ 호출\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "Label Studio 调用失败({0}):{1}"
  },
  {
   "en": "Cannot verify the git repository of the LoRA adapter model ({0}). From the second model onward, a vLLM serving must use a LoRA adapter in a git repository.",
   "es": "No se puede verificar el repositorio git del modelo adaptador LoRA ({0}). A partir del segundo modelo, un serving de vLLM debe usar un adaptador LoRA de un repositorio git.",
   "ja": "LoRAアダプターモデル({0})のgitリポジトリを確認できません。vLLMサービングの2番目以降のモデルは、gitリポジトリのLoRAアダプターである必要があります。",
   "ko": "LoRA 어댑터 모델({0})의 git 저장소를 확인할 수 없습니다 — vLLM 서빙의 2번째 모델부터는 git 저장소의 LoRA 어댑터여야 합니다.",
   "re": "^LoRA\\ 어댑터\\ 모델\\((.+?)\\)의\\ git\\ 저장소를\\ 확인할\\ 수\\ 없습니다\\ —\\ vLLM\\ 서빙의\\ 2번째\\ 모델부터는\\ git\\ 저장소의\\ LoRA\\ 어댑터여야\\ 합니다\\.$",
   "zh": "无法确认 LoRA 适配器模型({0})的 git 仓库。vLLM 服务从第 2 个模型开始必须是 git 仓库中的 LoRA 适配器。"
  },
  {
   "en": "Unable to resolve the host name of the MCP server address: {0}",
   "es": "No se puede resolver el nombre de host de la dirección del servidor MCP: {0}",
   "ja": "MCPサーバーアドレスのホスト名を解決できません: {0}",
   "ko": "MCP 서버 주소의 호스트 이름을 해석할 수 없습니다: {0}",
   "re": "^MCP\\ 서버\\ 주소의\\ 호스트\\ 이름을\\ 해석할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法解析 MCP 服务器地址的主机名:{0}"
  },
  {
   "en": "The MCP server did not respond at '{0}'.",
   "es": "El servidor MCP no respondió en '{0}'.",
   "ja": "MCPサーバーが'{0}'で応答しませんでした。",
   "ko": "MCP 서버가 '{0}' 에 응답하지 않았습니다.",
   "re": "^MCP\\ 서버가\\ '(.+?)'\\ 에\\ 응답하지\\ 않았습니다\\.$",
   "zh": "MCP 服务器在 '{0}' 没有响应。"
  },
  {
   "en": "Unable to connect to the MCP server: {0}",
   "es": "No se puede conectar con el servidor MCP: {0}",
   "ja": "MCPサーバーに接続できません: {0}",
   "ko": "MCP 서버에 연결할 수 없습니다: {0}",
   "re": "^MCP\\ 서버에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到 MCP 服务器:{0}"
  },
  {
   "en": "MCP error ({0}): {1}",
   "es": "Error de MCP ({0}): {1}",
   "ja": "MCPエラー({0}): {1}",
   "ko": "MCP 오류({0}): {1}",
   "re": "^MCP\\ 오류\\((.+?)\\):\\ (.+?)$",
   "zh": "MCP 错误({0}):{1}"
  },
  {
   "en": "The number of MIG instances cannot exceed {0}.",
   "es": "El número de instancias MIG no puede superar {0}.",
   "ja": "MIGインスタンスは{0}個を超えられません。",
   "ko": "MIG 인스턴스는 {0}개를 넘을 수 없습니다.",
   "re": "^MIG\\ 인스턴스는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "MIG 实例不能超过 {0} 个。"
  },
  {
   "en": "The MIG profile '{0}' ({1}GB) is not in the MIG_Profiles setting of '{2}'.",
   "es": "El perfil MIG '{0}' ({1} GB) no está en la configuración MIG_Profiles de '{2}'.",
   "ja": "MIGプロファイル'{0}'({1}GB)は'{2}'のMIG_Profiles設定にありません。",
   "ko": "MIG 프로필 '{0}'({1}GB) 은(는) '{2}' 의 MIG_Profiles 설정에 없습니다.",
   "re": "^MIG\\ 프로필\\ '(.+?)'\\((.+?)GB\\)\\ 은\\(는\\)\\ '(.+?)'\\ 의\\ MIG_Profiles\\ 설정에\\ 없습니다\\.$",
   "zh": "MIG 配置文件 '{0}'({1}GB)不在 '{2}' 的 MIG_Profiles 设置中。"
  },
  {
   "en": "MySQL connection failed: {0}",
   "es": "Error de conexión con MySQL: {0}",
   "ja": "MySQL接続に失敗しました: {0}",
   "ko": "MySQL 접속 실패: {0}",
   "re": "^MySQL\\ 접속\\ 실패:\\ (.+?)$",
   "zh": "MySQL 连接失败:{0}"
  },
  {
   "en": "OIDC discovery failed ({0}): {1}",
   "es": "Error en el descubrimiento de OIDC ({0}): {1}",
   "ja": "OIDCディスカバリーに失敗しました({0}): {1}",
   "ko": "OIDC 디스커버리 실패({0}): {1}",
   "re": "^OIDC\\ 디스커버리\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "OIDC 发现失败({0}):{1}"
  },
  {
   "en": "Source repository of OnCloud AI development template '{0}' (built-in {1})",
   "es": "Repositorio de código fuente de la plantilla de desarrollo de OnCloud AI '{0}' (integrada {1})",
   "ja": "OnCloud AI開発テンプレート'{0}'のソースリポジトリ(組み込み {1})",
   "ko": "OnCloud AI 개발 템플릿 '{0}' 소스 저장소 (내장 {1})",
   "re": "^OnCloud\\ AI\\ 개발\\ 템플릿\\ '(.+?)'\\ 소스\\ 저장소\\ \\(내장\\ (.+?)\\)$",
   "zh": "OnCloud AI 开发模板 '{0}' 的源码仓库(内置 {1})"
  },
  {
   "en": "Source repository of OnCloud AI development template '{0}' (origin: {1})",
   "es": "Repositorio de código fuente de la plantilla de desarrollo de OnCloud AI '{0}' (origen: {1})",
   "ja": "OnCloud AI開発テンプレート'{0}'のソースリポジトリ(元: {1})",
   "ko": "OnCloud AI 개발 템플릿 '{0}' 소스 저장소 (원본: {1})",
   "re": "^OnCloud\\ AI\\ 개발\\ 템플릿\\ '(.+?)'\\ 소스\\ 저장소\\ \\(원본:\\ (.+?)\\)$",
   "zh": "OnCloud AI 开发模板 '{0}' 的源码仓库(来源:{1})"
  },
  {
   "en": "Collected-file storage for OnCloud AI dataset '{0}' (auto-generated)",
   "es": "Almacén de archivos recopilados del conjunto de datos de OnCloud AI '{0}' (generado automáticamente)",
   "ja": "OnCloud AIデータセット'{0}'の収集ファイル保管庫(自動生成)",
   "ko": "OnCloud AI 데이터셋 '{0}' 수집 파일 보관소 (자동 생성)",
   "re": "^OnCloud\\ AI\\ 데이터셋\\ '(.+?)'\\ 수집\\ 파일\\ 보관소\\ \\(자동\\ 생성\\)$",
   "zh": "OnCloud AI 数据集 '{0}' 的采集文件存储库(自动生成)"
  },
  {
   "en": "OnCloud AI user template '{0}' (origin: {1})",
   "es": "Plantilla de usuario de OnCloud AI '{0}' (origen: {1})",
   "ja": "OnCloud AIユーザーテンプレート'{0}'(元: {1})",
   "ko": "OnCloud AI 사용자 템플릿 '{0}' (원본: {1})",
   "re": "^OnCloud\\ AI\\ 사용자\\ 템플릿\\ '(.+?)'\\ \\(원본:\\ (.+?)\\)$",
   "zh": "OnCloud AI 用户模板 '{0}'(来源:{1})"
  },
  {
   "en": "A PDF cannot exceed {0}MB.",
   "es": "Un PDF no puede superar {0} MB.",
   "ja": "PDFは{0}MBを超えられません。",
   "ko": "PDF 는 {0}MB 를 넘을 수 없습니다.",
   "re": "^PDF\\ 는\\ (.+?)MB\\ 를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "PDF 不能超过 {0}MB。"
  },
  {
   "en": "Failed to merge the PR: {0}",
   "es": "Error al fusionar el PR: {0}",
   "ja": "PRのマージに失敗しました: {0}",
   "ko": "PR 병합에 실패했습니다: {0}",
   "re": "^PR\\ 병합에\\ 실패했습니다:\\ (.+?)$",
   "zh": "合并 PR 失败:{0}"
  },
  {
   "en": "The PR cannot be merged: {0}",
   "es": "No se puede fusionar el PR: {0}",
   "ja": "PRをマージできません: {0}",
   "ko": "PR 을 병합할 수 없습니다: {0}",
   "re": "^PR\\ 을\\ 병합할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法合并 PR:{0}"
  },
  {
   "en": "Failed to read the PR: {0}",
   "es": "No se pudo leer el PR: {0}",
   "ja": "PRを読み取れませんでした: {0}",
   "ko": "PR 을 읽지 못했습니다: {0}",
   "re": "^PR\\ 을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "读取 PR 失败:{0}"
  },
  {
   "en": "PVC creation failed: {0}",
   "es": "Error al crear el PVC: {0}",
   "ja": "PVCの作成に失敗しました: {0}",
   "ko": "PVC 생성 실패: {0}",
   "re": "^PVC\\ 생성\\ 실패:\\ (.+?)$",
   "zh": "PVC 创建失败:{0}"
  },
  {
   "en": "Failed to get the Pod list: {0}",
   "es": "No se pudo obtener la lista de Pods: {0}",
   "ja": "Pod一覧を取得できませんでした: {0}",
   "ko": "Pod 목록을 가져오지 못했습니다: {0}",
   "re": "^Pod\\ 목록을\\ 가져오지\\ 못했습니다:\\ (.+?)$",
   "zh": "获取 Pod 列表失败:{0}"
  },
  {
   "en": "Failed to retrieve the Pod list: {0}",
   "es": "No se pudo consultar la lista de Pods: {0}",
   "ja": "Pod一覧を取得できませんでした: {0}",
   "ko": "Pod 목록을 조회하지 못했습니다: {0}",
   "re": "^Pod\\ 목록을\\ 조회하지\\ 못했습니다:\\ (.+?)$",
   "zh": "查询 Pod 列表失败:{0}"
  },
  {
   "en": "Failed to get the Pod status ({0}).",
   "es": "No se pudo obtener el estado del Pod ({0}).",
   "ja": "Podの状態を取得できませんでした({0})。",
   "ko": "Pod 상태를 가져오지 못했습니다({0}).",
   "re": "^Pod\\ 상태를\\ 가져오지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "获取 Pod 状态失败({0})。"
  },
  {
   "en": "Prometheus error response: {0}",
   "es": "Respuesta de error de Prometheus: {0}",
   "ja": "Prometheusのエラーレスポンス: {0}",
   "ko": "Prometheus 오류 응답: {0}",
   "re": "^Prometheus\\ 오류\\ 응답:\\ (.+?)$",
   "zh": "Prometheus 错误响应:{0}"
  },
  {
   "en": "Prometheus error: {0}",
   "es": "Error de Prometheus: {0}",
   "ja": "Prometheusエラー: {0}",
   "ko": "Prometheus 오류: {0}",
   "re": "^Prometheus\\ 오류:\\ (.+?)$",
   "zh": "Prometheus 错误:{0}"
  },
  {
   "en": "Prometheus query failed: {0}",
   "es": "Error en la consulta a Prometheus: {0}",
   "ja": "Prometheusの照会に失敗しました: {0}",
   "ko": "Prometheus 조회 실패: {0}",
   "re": "^Prometheus\\ 조회\\ 실패:\\ (.+?)$",
   "zh": "Prometheus 查询失败:{0}"
  },
  {
   "en": "Prometheus query failed: {0}",
   "es": "Error en la consulta a Prometheus: {0}",
   "ja": "Prometheusのクエリに失敗しました: {0}",
   "ko": "Prometheus 질의 실패: {0}",
   "re": "^Prometheus\\ 질의\\ 실패:\\ (.+?)$",
   "zh": "Prometheus 查询失败:{0}"
  },
  {
   "en": "Only the development environment owner, an administrator member, or the requester can close or reopen a Pull Request (or the '{0}' permission is required).",
   "es": "Solo el propietario del entorno de desarrollo, un miembro administrador o el solicitante pueden cerrar o reabrir un Pull Request (o se requiere el permiso '{0}').",
   "ja": "Pull Requestのクローズ・再オープンは、開発環境の所有者・管理者メンバーまたはリクエスト者のみ可能です(または'{0}'権限が必要です)。",
   "ko": "Pull Request 닫기·재오픈은 개발환경 소유자·관리자 멤버 또는 요청자만 할 수 있습니다(또는 '{0}' 권한이 필요합니다).",
   "re": "^Pull\\ Request\\ 닫기·재오픈은\\ 개발환경\\ 소유자·관리자\\ 멤버\\ 또는\\ 요청자만\\ 할\\ 수\\ 있습니다\\(또는\\ '(.+?)'\\ 권한이\\ 필요합니다\\)\\.$",
   "zh": "只有开发环境所有者、管理员成员或请求者才能关闭或重新打开 Pull Request(或需要 '{0}' 权限)。"
  },
  {
   "en": "Failed to save the README: {0}",
   "es": "No se pudo guardar el README: {0}",
   "ja": "READMEを保存できませんでした: {0}",
   "ko": "README 를 저장하지 못했습니다: {0}",
   "re": "^README\\ 를\\ 저장하지\\ 못했습니다:\\ (.+?)$",
   "zh": "保存 README 失败:{0}"
  },
  {
   "en": "Role '{0}' already exists.",
   "es": "El Role '{0}' ya existe.",
   "ja": "Role'{0}'はすでに存在します。",
   "ko": "Role '{0}' 은(는) 이미 존재합니다.",
   "re": "^Role\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "Role '{0}' 已存在。"
  },
  {
   "en": "Role '{0}' cannot be deleted because resources reference it.",
   "es": "No se puede eliminar el Role '{0}' porque hay recursos que lo referencian.",
   "ja": "Role'{0}'を参照しているリソースがあるため削除できません。",
   "ko": "Role '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^Role\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "有资源引用 Role '{0}',无法删除。"
  },
  {
   "en": "Role '{0}' not found.",
   "es": "No se encontró el Role '{0}'.",
   "ja": "Role'{0}'が見つかりません。",
   "ko": "Role '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^Role\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 Role '{0}'。"
  },
  {
   "en": "SFTP stack creation failed: {0}",
   "es": "Error al crear el stack de SFTP: {0}",
   "ja": "SFTPスタックの作成に失敗しました: {0}",
   "ko": "SFTP 스택 생성 실패: {0}",
   "re": "^SFTP\\ 스택\\ 생성\\ 실패:\\ (.+?)$",
   "zh": "SFTP 堆栈创建失败:{0}"
  },
  {
   "en": "SFTP connection failed: {0}",
   "es": "Error de conexión SFTP: {0}",
   "ja": "SFTP接続に失敗しました: {0}",
   "ko": "SFTP 접속 실패: {0}",
   "re": "^SFTP\\ 접속\\ 실패:\\ (.+?)$",
   "zh": "SFTP 连接失败:{0}"
  },
  {
   "en": "The SVG contains disallowed content: {0}",
   "es": "El SVG contiene contenido no permitido: {0}",
   "ja": "SVGに許可されていない内容があります: {0}",
   "ko": "SVG 에 허용되지 않는 내용이 있습니다: {0}",
   "re": "^SVG\\ 에\\ 허용되지\\ 않는\\ 내용이\\ 있습니다:\\ (.+?)$",
   "zh": "SVG 中含有不允许的内容:{0}"
  },
  {
   "en": "Secret item '{0}' not found.",
   "es": "No se encontró el elemento Secret '{0}'.",
   "ja": "Secret項目'{0}'が見つかりません。",
   "ko": "Secret 아이템 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^Secret\\ 아이템\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 Secret 条目 '{0}'。"
  },
  {
   "en": "StorageClass '{0}' is already registered in this cluster.",
   "es": "La StorageClass '{0}' ya está registrada en este clúster.",
   "ja": "StorageClass'{0}'はこのクラスターにすでに登録されています。",
   "ko": "StorageClass '{0}' 은(는) 이 클러스터에 이미 등록되어 있습니다.",
   "re": "^StorageClass\\ '(.+?)'\\ 은\\(는\\)\\ 이\\ 클러스터에\\ 이미\\ 등록되어\\ 있습니다\\.$",
   "zh": "StorageClass '{0}' 已在此集群中注册。"
  },
  {
   "en": "StorageClass '{0}' cannot be deleted because volumes use it.",
   "es": "No se puede eliminar la StorageClass '{0}' porque hay volúmenes que la usan.",
   "ja": "StorageClass'{0}'を使用しているボリュームがあるため削除できません。",
   "ko": "StorageClass '{0}' 을(를) 사용하는 볼륨이 있어 삭제할 수 없습니다.",
   "re": "^StorageClass\\ '(.+?)'\\ 을\\(를\\)\\ 사용하는\\ 볼륨이\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "有卷正在使用 StorageClass '{0}',无法删除。"
  },
  {
   "en": "StorageClass '{0}' not found.",
   "es": "No se encontró la StorageClass '{0}'.",
   "ja": "StorageClass'{0}'が見つかりません。",
   "ko": "StorageClass '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^StorageClass\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "找不到 StorageClass '{0}'。"
  },
  {
   "en": "Unable to parse the YAML: {0}",
   "es": "No se puede interpretar el YAML: {0}",
   "ja": "YAMLを解析できません: {0}",
   "ko": "YAML 을 해석할 수 없습니다: {0}",
   "re": "^YAML\\ 을\\ 해석할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法解析 YAML:{0}"
  },
  {
   "en": "[Tool call rejected] {0}",
   "es": "[Llamada a herramienta rechazada] {0}",
   "ja": "[ツール呼び出しの拒否] {0}",
   "ko": "[도구 호출 거절] {0}",
   "re": "^\\[도구\\ 호출\\ 거절\\]\\ (.+?)$",
   "zh": "[工具调用被拒绝] {0}"
  },
  {
   "en": "accessPolicy.{0} must be a list of strings.",
   "es": "accessPolicy.{0} debe ser una lista de cadenas.",
   "ja": "accessPolicy.{0}は文字列のリストである必要があります。",
   "ko": "accessPolicy.{0} 는 문자열 목록이어야 합니다.",
   "re": "^accessPolicy\\.(.+?)\\ 는\\ 문자열\\ 목록이어야\\ 합니다\\.$",
   "zh": "accessPolicy.{0} 必须是字符串列表。"
  },
  {
   "en": "action must be one of {0}.",
   "es": "action debe ser uno de {0}.",
   "ja": "actionは{0}のいずれかである必要があります。",
   "ko": "action 값은 {0} 중 하나여야 합니다.",
   "re": "^action\\ 값은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "action 必须是 {0} 之一。"
  },
  {
   "en": "agent-service call failed: {0}",
   "es": "Error en la llamada a agent-service: {0}",
   "ja": "agent-serviceの呼び出しに失敗しました: {0}",
   "ko": "agent-service 호출 실패: {0}",
   "re": "^agent\\-service\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "agent-service 调用失败:{0}"
  },
  {
   "en": "Failed to read agent.yaml as YAML: {0}",
   "es": "No se pudo leer agent.yaml como YAML: {0}",
   "ja": "agent.yamlをYAMLとして読み取れませんでした: {0}",
   "ko": "agent.yaml 을 YAML 로 읽지 못했습니다: {0}",
   "re": "^agent\\.yaml\\ 을\\ YAML\\ 로\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法将 agent.yaml 作为 YAML 读取:{0}"
  },
  {
   "en": "agentId cannot exceed {0} characters.",
   "es": "agentId no puede superar {0} caracteres.",
   "ja": "agentIdは{0}文字を超えられません。",
   "ko": "agentId 는 {0}자를 넘을 수 없습니다.",
   "re": "^agentId\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "agentId 不能超过 {0} 个字符。"
  },
  {
   "en": "Unknown method in allowedMethods: {0}",
   "es": "Método desconocido en allowedMethods: {0}",
   "ja": "allowedMethodsに不明なメソッドがあります: {0}",
   "ko": "allowedMethods 에 알 수 없는 메서드: {0}",
   "re": "^allowedMethods\\ 에\\ 알\\ 수\\ 없는\\ 메서드:\\ (.+?)$",
   "zh": "allowedMethods 中有未知方法:{0}"
  },
  {
   "en": "argRules must be an array of {0} items or fewer.",
   "es": "argRules debe ser un array de {0} elementos como máximo.",
   "ja": "argRulesは{0}個以下の配列である必要があります。",
   "ko": "argRules 는 {0}개 이하의 배열이어야 합니다.",
   "re": "^argRules\\ 는\\ (.+?)개\\ 이하의\\ 배열이어야\\ 합니다\\.$",
   "zh": "argRules 必须是不超过 {0} 项的数组。"
  },
  {
   "en": "attachments[{0}] must be an object.",
   "es": "attachments[{0}] debe ser un objeto.",
   "ja": "attachments[{0}]はオブジェクトである必要があります。",
   "ko": "attachments[{0}] 는 객체여야 합니다.",
   "re": "^attachments\\[(.+?)\\]\\ 는\\ 객체여야\\ 합니다\\.$",
   "zh": "attachments[{0}] 必须是对象。"
  },
  {
   "en": "autoScaling.metric must be one of {0}.",
   "es": "autoScaling.metric debe ser uno de {0}.",
   "ja": "autoScaling.metricは{0}のいずれかである必要があります。",
   "ko": "autoScaling.metric 은 {0} 중 하나여야 합니다.",
   "re": "^autoScaling\\.metric\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "autoScaling.metric 必须是 {0} 之一。"
  },
  {
   "en": "avatarId '{0}' is not in the built-in avatar catalog.",
   "es": "avatarId '{0}' no está en el catálogo de avatares integrado.",
   "ja": "avatarId'{0}'は組み込みアバターカタログにありません。",
   "ko": "avatarId '{0}' 는 내장 아바타 카탈로그에 없습니다.",
   "re": "^avatarId\\ '(.+?)'\\ 는\\ 내장\\ 아바타\\ 카탈로그에\\ 없습니다\\.$",
   "zh": "avatarId '{0}' 不在内置头像目录中。"
  },
  {
   "en": "avatarId cannot exceed {0} characters.",
   "es": "avatarId no puede superar {0} caracteres.",
   "ja": "avatarIdは{0}文字を超えられません。",
   "ko": "avatarId 는 {0}자를 넘을 수 없습니다.",
   "re": "^avatarId\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "avatarId 不能超过 {0} 个字符。"
  },
  {
   "en": "budget.defaultMonthlyTokens ({0}) cannot exceed the agent limit maxMonthlyTokens ({1}).",
   "es": "budget.defaultMonthlyTokens ({0}) no puede superar el límite del agente maxMonthlyTokens ({1}).",
   "ja": "budget.defaultMonthlyTokens({0})はエージェント上限のmaxMonthlyTokens({1})を超えられません。",
   "ko": "budget.defaultMonthlyTokens({0})는 에이전트 상한 maxMonthlyTokens({1})를 넘을 수 없습니다.",
   "re": "^budget\\.defaultMonthlyTokens\\((.+?)\\)는\\ 에이전트\\ 상한\\ maxMonthlyTokens\\((.+?)\\)를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "budget.defaultMonthlyTokens({0})不能超过智能体上限 maxMonthlyTokens({1})。"
  },
  {
   "en": "cache.ttlSeconds must be 1 to {0} seconds.",
   "es": "cache.ttlSeconds debe ser de 1 a {0} segundos.",
   "ja": "cache.ttlSecondsは1~{0}秒です。",
   "ko": "cache.ttlSeconds 는 1~{0} 초.",
   "re": "^cache\\.ttlSeconds\\ 는\\ 1\\~(.+?)\\ 초\\.$",
   "zh": "cache.ttlSeconds 为 1 到 {0} 秒。"
  },
  {
   "en": "cases[{0}] must be an object.",
   "es": "cases[{0}] debe ser un objeto.",
   "ja": "cases[{0}]はオブジェクトである必要があります。",
   "ko": "cases[{0}] 는 객체여야 합니다.",
   "re": "^cases\\[(.+?)\\]\\ 는\\ 객체여야\\ 합니다\\.$",
   "zh": "cases[{0}] 必须是对象。"
  },
  {
   "en": "cases[{0}].mustInclude must be a list.",
   "es": "cases[{0}].mustInclude debe ser una lista.",
   "ja": "cases[{0}].mustIncludeはリストである必要があります。",
   "ko": "cases[{0}].mustInclude 는 목록이어야 합니다.",
   "re": "^cases\\[(.+?)\\]\\.mustInclude\\ 는\\ 목록이어야\\ 합니다\\.$",
   "zh": "cases[{0}].mustInclude 必须是列表。"
  },
  {
   "en": "cases[{0}].question cannot be empty.",
   "es": "cases[{0}].question no puede estar vacío.",
   "ja": "cases[{0}].questionは空にできません。",
   "ko": "cases[{0}].question 은 비울 수 없습니다.",
   "re": "^cases\\[(.+?)\\]\\.question\\ 은\\ 비울\\ 수\\ 없습니다\\.$",
   "zh": "cases[{0}].question 不能为空。"
  },
  {
   "en": "cases[{0}].question is too long ({1} characters).",
   "es": "cases[{0}].question es demasiado largo ({1} caracteres).",
   "ja": "cases[{0}].questionが長すぎます({1}文字)。",
   "ko": "cases[{0}].question 이 너무 깁니다({1}자).",
   "re": "^cases\\[(.+?)\\]\\.question\\ 이\\ 너무\\ 깁니다\\((.+?)자\\)\\.$",
   "zh": "cases[{0}].question 过长({1} 个字符)。"
  },
  {
   "en": "catalogs must be an array of {0} items or fewer.",
   "es": "catalogs debe ser un array de {0} elementos como máximo.",
   "ja": "catalogsは{0}個以下の配列である必要があります。",
   "ko": "catalogs 는 {0}개 이하의 배열이어야 합니다.",
   "re": "^catalogs\\ 는\\ (.+?)개\\ 이하의\\ 배열이어야\\ 합니다\\.$",
   "zh": "catalogs 必须是不超过 {0} 项的数组。"
  },
  {
   "en": "ci: Apply workflow for CI '{0}'{1}",
   "es": "ci: Aplicar el workflow del CI '{0}'{1}",
   "ja": "ci: CI'{0}'のワークフローを適用{1}",
   "ko": "ci: CI '{0}' 워크플로 적용{1}",
   "re": "^ci:\\ CI\\ '(.+?)'\\ 워크플로\\ 적용(.+?)$",
   "zh": "ci:应用 CI '{0}' 的工作流{1}"
  },
  {
   "en": "condition must be a string of at most {0} characters.",
   "es": "condition debe ser una cadena de {0} caracteres como máximo.",
   "ja": "condition は {0} 文字以下の文字列である必要があります。",
   "ko": "condition 은 {0}자 이하의 문자열이어야 합니다.",
   "re": "^condition\\ 은\\ (.+?)자\\ 이하의\\ 문자열이어야\\ 합니다\\.$",
   "zh": "condition 必须是不超过 {0} 个字符的字符串。"
  },
  {
   "en": "config.{0} is required (it can be filled in with discover).",
   "es": "Se requiere config.{0} (se puede rellenar con discover).",
   "ja": "config.{0}が必要です(discoverで入力できます)。",
   "ko": "config.{0} 가 필요합니다(discover 로 채울 수 있습니다).",
   "re": "^config\\.(.+?)\\ 가\\ 필요합니다\\(discover\\ 로\\ 채울\\ 수\\ 있습니다\\)\\.$",
   "zh": "需要 config.{0}(可通过 discover 填写)。"
  },
  {
   "en": "content cannot exceed {0} bytes.",
   "es": "content no puede superar {0} bytes.",
   "ja": "contentは{0}バイトを超えられません。",
   "ko": "content 는 {0}바이트를 넘을 수 없습니다.",
   "re": "^content\\ 는\\ (.+?)바이트를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "content 不能超过 {0} 字节。"
  },
  {
   "en": "count must be an integer between 1 and {0}.",
   "es": "count debe ser un entero entre 1 y {0}.",
   "ja": "countは1~{0}の整数である必要があります。",
   "ko": "count 는 1~{0} 사이 정수여야 합니다.",
   "re": "^count\\ 는\\ 1\\~(.+?)\\ 사이\\ 정수여야\\ 합니다\\.$",
   "zh": "count 必须是 1 到 {0} 之间的整数。"
  },
  {
   "en": "Keys in data cannot exceed {0} characters.",
   "es": "Las claves de data no pueden superar {0} caracteres.",
   "ja": "dataのキーは{0}文字を超えられません。",
   "ko": "data 의 키는 {0}자를 넘을 수 없습니다.",
   "re": "^data\\ 의\\ 키는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "data 的键不能超过 {0} 个字符。"
  },
  {
   "en": "The value of data['{0}'] must be a string.",
   "es": "El valor de data['{0}'] debe ser una cadena.",
   "ja": "data['{0}']の値は文字列である必要があります。",
   "ko": "data['{0}'] 값은 문자열이어야 합니다.",
   "re": "^data\\['(.+?)'\\]\\ 값은\\ 문자열이어야\\ 합니다\\.$",
   "zh": "data['{0}'] 的值必须是字符串。"
  },
  {
   "en": "Unable to connect to dataset-service: {0}",
   "es": "No se puede conectar con dataset-service: {0}",
   "ja": "dataset-serviceに接続できません: {0}",
   "ko": "dataset-service 에 연결할 수 없습니다: {0}",
   "re": "^dataset\\-service\\ 에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到 dataset-service:{0}"
  },
  {
   "en": "dataset-service: ingestion schedule DAG for {0} ({1})",
   "es": "dataset-service: DAG de programación de ingesta de {0} ({1})",
   "ja": "dataset-service: {0}({1})の収集スケジュールDAG",
   "ko": "dataset-service: {0} ({1}) 수집 스케줄 DAG",
   "re": "^dataset\\-service:\\ (.+?)\\ \\((.+?)\\)\\ 수집\\ 스케줄\\ DAG$",
   "zh": "dataset-service:{0}({1})的采集调度 DAG"
  },
  {
   "en": "dataset-service: remove ingestion schedule DAG for {0}",
   "es": "dataset-service: eliminar el DAG de programación de ingesta de {0}",
   "ja": "dataset-service: {0}の収集スケジュールDAGを削除",
   "ko": "dataset-service: {0} 수집 스케줄 DAG 제거",
   "re": "^dataset\\-service:\\ (.+?)\\ 수집\\ 스케줄\\ DAG\\ 제거$",
   "zh": "dataset-service:移除 {0} 的采集调度 DAG"
  },
  {
   "en": "If datasetType is '{0}', gitUser and gitRepo are required.",
   "es": "Si datasetType es '{0}', se requieren gitUser y gitRepo.",
   "ja": "datasetTypeが'{0}'の場合、gitUserとgitRepoが必要です。",
   "ko": "datasetType 이 '{0}' 이면 gitUser 와 gitRepo 가 필요합니다.",
   "re": "^datasetType\\ 이\\ '(.+?)'\\ 이면\\ gitUser\\ 와\\ gitRepo\\ 가\\ 필요합니다\\.$",
   "zh": "当 datasetType 为 '{0}' 时,需要 gitUser 和 gitRepo。"
  },
  {
   "en": "decision must be one of {0}.",
   "es": "decision debe ser uno de {0}.",
   "ja": "decisionは{0}のいずれかである必要があります。",
   "ko": "decision 은 {0} 중 하나여야 합니다.",
   "re": "^decision\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "decision 必须是 {0} 之一。"
  },
  {
   "en": "delegateUserId cannot exceed {0} characters.",
   "es": "delegateUserId no puede superar {0} caracteres.",
   "ja": "delegateUserIdは{0}文字を超えられません。",
   "ko": "delegateUserId 는 {0}자를 넘을 수 없습니다.",
   "re": "^delegateUserId\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "delegateUserId 不能超过 {0} 个字符。"
  },
  {
   "en": "description must be a string of {0} characters or fewer.",
   "es": "description debe ser una cadena de {0} caracteres como máximo.",
   "ja": "descriptionは{0}文字以下の文字列である必要があります。",
   "ko": "description 은 {0}자 이하 문자열이어야 합니다.",
   "re": "^description\\ 은\\ (.+?)자\\ 이하\\ 문자열이어야\\ 합니다\\.$",
   "zh": "description 必须是不超过 {0} 个字符的字符串。"
  },
  {
   "en": "description cannot exceed {0} characters.",
   "es": "description no puede superar {0} caracteres.",
   "ja": "descriptionは{0}文字を超えられません。",
   "ko": "description 은 {0}자를 넘을 수 없습니다.",
   "re": "^description\\ 은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "description 不能超过 {0} 个字符。"
  },
  {
   "en": "Unable to reach development-service: {0}",
   "es": "No se puede alcanzar development-service: {0}",
   "ja": "development-serviceに到達できません: {0}",
   "ko": "development-service 에 닿지 못했습니다: {0}",
   "re": "^development\\-service\\ 에\\ 닿지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法连接到 development-service:{0}"
  },
  {
   "en": "direction must be one of {0}.",
   "es": "direction debe ser uno de {0}.",
   "ja": "directionは{0}のいずれかである必要があります。",
   "ko": "direction 은 {0} 중 하나여야 합니다.",
   "re": "^direction\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "direction 必须是 {0} 之一。"
  },
  {
   "en": "direction must be one of {0}.",
   "es": "direction debe ser uno de {0}.",
   "ja": "direction は {0} のいずれかです。",
   "ko": "direction 은 {0} 중 하나입니다.",
   "re": "^direction\\ 은\\ (.+?)\\ 중\\ 하나입니다\\.$",
   "zh": "direction 必须是 {0} 之一。"
  },
  {
   "en": "dtype must be one of {0}.",
   "es": "dtype debe ser uno de {0}.",
   "ja": "dtypeは{0}のいずれかである必要があります。",
   "ko": "dtype 은 {0} 중 하나여야 합니다.",
   "re": "^dtype\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "dtype 必须是 {0} 之一。"
  },
  {
   "en": "edges cannot exceed {0} items.",
   "es": "edges no puede superar {0} elementos.",
   "ja": "edgesは{0}個を超えられません。",
   "ko": "edges 는 {0}개를 넘을 수 없습니다.",
   "re": "^edges\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "edges 不能超过 {0} 项。"
  },
  {
   "en": "edges has a duplicate id '{0}'.",
   "es": "edges tiene un id duplicado '{0}'.",
   "ja": "edgesに重複したid'{0}'があります。",
   "ko": "edges 에 중복된 id '{0}' 가 있습니다.",
   "re": "^edges\\ 에\\ 중복된\\ id\\ '(.+?)'\\ 가\\ 있습니다\\.$",
   "zh": "edges 中存在重复的 id '{0}'。"
  },
  {
   "en": "embedTooltip must be {0} characters or fewer.",
   "es": "embedTooltip debe tener {0} caracteres como máximo.",
   "ja": "embedTooltipは{0}文字以下である必要があります。",
   "ko": "embedTooltip 은 {0}자 이하여야 합니다.",
   "re": "^embedTooltip\\ 은\\ (.+?)자\\ 이하여야\\ 합니다\\.$",
   "zh": "embedTooltip 不能超过 {0} 个字符。"
  },
  {
   "en": "entities must be {0} items or fewer.",
   "es": "entities debe tener {0} elementos como máximo.",
   "ja": "entitiesは{0}個以下である必要があります。",
   "ko": "entities 는 {0}개 이하여야 합니다.",
   "re": "^entities\\ 는\\ (.+?)개\\ 이하여야\\ 합니다\\.$",
   "zh": "entities 不能超过 {0} 项。"
  },
  {
   "en": "entities[{0}] is missing the join key of feature view '{1}': {2}",
   "es": "A entities[{0}] le falta la clave de unión de la vista de características '{1}': {2}",
   "ja": "entities[{0}]にフィーチャービュー'{1}'の結合キーがありません: {2}",
   "ko": "entities[{0}] 에 피처 뷰 '{1}' 의 조인 키가 없습니다: {2}",
   "re": "^entities\\[(.+?)\\]\\ 에\\ 피처\\ 뷰\\ '(.+?)'\\ 의\\ 조인\\ 키가\\ 없습니다:\\ (.+?)$",
   "zh": "entities[{0}] 缺少特征视图 '{1}' 的连接键:{2}"
  },
  {
   "en": "entity must be an object with 1 to {0} keys.",
   "es": "entity debe ser un objeto con entre 1 y {0} claves.",
   "ja": "entityは1~{0}個のキーを持つオブジェクトである必要があります。",
   "ko": "entity 는 1~{0}개 키를 가진 객체여야 합니다.",
   "re": "^entity\\ 는\\ 1\\~(.+?)개\\ 키를\\ 가진\\ 객체여야\\ 합니다\\.$",
   "zh": "entity 必须是包含 1 到 {0} 个键的对象。"
  },
  {
   "en": "The environment value must be one of {0}.",
   "es": "El valor de environment debe ser uno de {0}.",
   "ja": "environmentの値は{0}のいずれかである必要があります。",
   "ko": "environment 값은 {0} 중 하나여야 합니다.",
   "re": "^environment\\ 값은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "environment 的值必须是 {0} 之一。"
  },
  {
   "en": "environment must be one of {0}.",
   "es": "environment debe ser uno de {0}.",
   "ja": "environmentは{0}のいずれかである必要があります。",
   "ko": "environment 는 {0} 중 하나여야 합니다.",
   "re": "^environment\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "environment 必须是 {0} 之一。"
  },
  {
   "en": "execution must be one of {0}.",
   "es": "execution debe ser uno de {0}.",
   "ja": "executionは{0}のいずれかである必要があります。",
   "ko": "execution 은 {0} 중 하나여야 합니다.",
   "re": "^execution\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "execution 必须是 {0} 之一。"
  },
  {
   "en": "executor must be one of {0}.",
   "es": "executor debe ser uno de {0}.",
   "ja": "executorは{0}のいずれかである必要があります。",
   "ko": "executor 는 {0} 중 하나여야 합니다.",
   "re": "^executor\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "executor 必须是 {0} 之一。"
  },
  {
   "en": "expiresInDays must be an integer from 1 to {0}.",
   "es": "expiresInDays debe ser un entero de 1 a {0}.",
   "ja": "expiresInDaysは1以上{0}以下の整数である必要があります。",
   "ko": "expiresInDays 는 1 이상 {0} 이하의 정수여야 합니다.",
   "re": "^expiresInDays\\ 는\\ 1\\ 이상\\ (.+?)\\ 이하의\\ 정수여야\\ 합니다\\.$",
   "zh": "expiresInDays 必须是大于等于 1 且不超过 {0} 的整数。"
  },
  {
   "en": "feature-store-service: materialization schedule DAG for {0} ({1})",
   "es": "feature-store-service: DAG de programación de materialización de {0} ({1})",
   "ja": "feature-store-service: {0}({1})のマテリアライズスケジュールDAG",
   "ko": "feature-store-service: {0} ({1}) 머티리얼라이즈 스케줄 DAG",
   "re": "^feature\\-store\\-service:\\ (.+?)\\ \\((.+?)\\)\\ 머티리얼라이즈\\ 스케줄\\ DAG$",
   "zh": "feature-store-service:{0}({1})的物化调度 DAG"
  },
  {
   "en": "feature-store-service: remove materialization schedule DAG for {0}",
   "es": "feature-store-service: eliminar el DAG de programación de materialización de {0}",
   "ja": "feature-store-service: {0}のマテリアライズスケジュールDAGを削除",
   "ko": "feature-store-service: {0} 머티리얼라이즈 스케줄 DAG 제거",
   "re": "^feature\\-store\\-service:\\ (.+?)\\ 머티리얼라이즈\\ 스케줄\\ DAG\\ 제거$",
   "zh": "feature-store-service:移除 {0} 的物化调度 DAG"
  },
  {
   "en": "features must be a list of {0} items or fewer.",
   "es": "features debe ser una lista de {0} elementos como máximo.",
   "ja": "featuresは{0}個以下のリストである必要があります。",
   "ko": "features 는 {0}개 이하의 목록이어야 합니다.",
   "re": "^features\\ 는\\ (.+?)개\\ 이하의\\ 목록이어야\\ 합니다\\.$",
   "zh": "features 必须是不超过 {0} 项的列表。"
  },
  {
   "en": "fileSettings.{0} must be a boolean.",
   "es": "fileSettings.{0} debe ser un booleano.",
   "ja": "fileSettings.{0}はbooleanである必要があります。",
   "ko": "fileSettings.{0} 는 boolean 이어야 합니다.",
   "re": "^fileSettings\\.(.+?)\\ 는\\ boolean\\ 이어야\\ 합니다\\.$",
   "zh": "fileSettings.{0} 必须是 boolean。"
  },
  {
   "en": "flow cannot exceed {0} items.",
   "es": "flow no puede superar {0} elementos.",
   "ja": "flowは{0}個を超えられません。",
   "ko": "flow 는 {0}개를 넘을 수 없습니다.",
   "re": "^flow\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "flow 不能超过 {0} 项。"
  },
  {
   "en": "flow has a duplicate id '{0}'.",
   "es": "flow tiene un id duplicado '{0}'.",
   "ja": "flowに重複したid'{0}'があります。",
   "ko": "flow 에 중복된 id '{0}' 가 있습니다.",
   "re": "^flow\\ 에\\ 중복된\\ id\\ '(.+?)'\\ 가\\ 있습니다\\.$",
   "zh": "flow 中存在重复的 id '{0}'。"
  },
  {
   "en": "flow has a duplicate task id '{0}'.",
   "es": "flow tiene un task id duplicado '{0}'.",
   "ja": "flowに重複したtask id'{0}'があります。",
   "ko": "flow 에 중복된 task id '{0}' 가 있습니다.",
   "re": "^flow\\ 에\\ 중복된\\ task\\ id\\ '(.+?)'\\ 가\\ 있습니다\\.$",
   "zh": "flow 中存在重复的 task id '{0}'。"
  },
  {
   "en": "Keys in formValues cannot exceed {0} characters.",
   "es": "Las claves de formValues no pueden superar {0} caracteres.",
   "ja": "formValuesのキーは{0}文字を超えられません。",
   "ko": "formValues 의 키는 {0}자를 넘을 수 없습니다.",
   "re": "^formValues\\ 의\\ 키는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "formValues 的键不能超过 {0} 个字符。"
  },
  {
   "en": "The value of formValues['{0}'] must be a string.",
   "es": "El valor de formValues['{0}'] debe ser una cadena.",
   "ja": "formValues['{0}']の値は文字列である必要があります。",
   "ko": "formValues['{0}'] 값은 문자열이어야 합니다.",
   "re": "^formValues\\['(.+?)'\\]\\ 값은\\ 문자열이어야\\ 합니다\\.$",
   "zh": "formValues['{0}'] 的值必须是字符串。"
  },
  {
   "en": "git pull failed: {0}",
   "es": "Error en git pull: {0}",
   "ja": "git pullに失敗しました: {0}",
   "ko": "git pull 실패: {0}",
   "re": "^git\\ pull\\ 실패:\\ (.+?)$",
   "zh": "git pull 失败:{0}"
  },
  {
   "en": "git pull failed: {0}",
   "es": "git pull ha fallado: {0}",
   "ja": "git pullが失敗しました: {0}",
   "ko": "git pull 이 실패했습니다: {0}",
   "re": "^git\\ pull\\ 이\\ 실패했습니다:\\ (.+?)$",
   "zh": "git pull 执行失败:{0}"
  },
  {
   "en": "git {0} failed: {1}",
   "es": "Error en git {0}: {1}",
   "ja": "git {0}に失敗しました: {1}",
   "ko": "git {0} 실패: {1}",
   "re": "^git\\ (.+?)\\ 실패:\\ (.+?)$",
   "zh": "git {0} 失败:{1}"
  },
  {
   "en": "git {0} did not finish within {1} seconds.",
   "es": "git {0} no terminó en {1} segundos.",
   "ja": "git {0}が{1}秒以内に完了しませんでした。",
   "ko": "git {0} 이 {1}초 안에 끝나지 않았습니다.",
   "re": "^git\\ (.+?)\\ 이\\ (.+?)초\\ 안에\\ 끝나지\\ 않았습니다\\.$",
   "zh": "git {0} 未在 {1} 秒内完成。"
  },
  {
   "en": "Reducing the grid to {0}×{1} would put existing widgets (which need {2}×{3}) out of range.",
   "es": "Reducir la cuadrícula (grid) a {0}×{1} dejaría fuera de rango los widgets existentes (que necesitan {2}×{3}).",
   "ja": "gridを{0}×{1}に縮小すると、既存のウィジェット({2}×{3}が必要)が範囲外になります。",
   "ko": "grid 를 {0}×{1} 로 줄이면 기존 위젯({2}×{3} 필요)이 범위를 벗어납니다.",
   "re": "^grid\\ 를\\ (.+?)×(.+?)\\ 로\\ 줄이면\\ 기존\\ 위젯\\((.+?)×(.+?)\\ 필요\\)이\\ 범위를\\ 벗어납니다\\.$",
   "zh": "将 grid 缩小为 {0}×{1} 会使现有小组件(需要 {2}×{3})超出范围。"
  },
  {
   "en": "groups[{0}].code must be a unique identifier starting with a lowercase English letter.",
   "es": "groups[{0}].code debe ser un identificador único que empiece por una letra minúscula del alfabeto inglés.",
   "ja": "groups[{0}].codeは英小文字で始まる一意の識別子である必要があります。",
   "ko": "groups[{0}].code 는 영문 소문자로 시작하는 고유 식별자여야 합니다.",
   "re": "^groups\\[(.+?)\\]\\.code\\ 는\\ 영문\\ 소문자로\\ 시작하는\\ 고유\\ 식별자여야\\ 합니다\\.$",
   "zh": "groups[{0}].code 必须是以英文小写字母开头的唯一标识符。"
  },
  {
   "en": "guardrails.bannedWords.words must be an array of {0} items or fewer.",
   "es": "guardrails.bannedWords.words debe ser un array de {0} elementos como máximo.",
   "ja": "guardrails.bannedWords.wordsは{0}個以下の配列である必要があります。",
   "ko": "guardrails.bannedWords.words 는 {0}개 이하 배열.",
   "re": "^guardrails\\.bannedWords\\.words\\ 는\\ (.+?)개\\ 이하\\ 배열\\.$",
   "zh": "guardrails.bannedWords.words 必须是不超过 {0} 项的数组。"
  },
  {
   "en": "guardrails.pii.categories must be chosen from {0}.",
   "es": "guardrails.pii.categories debe elegirse entre {0}.",
   "ja": "guardrails.pii.categoriesは{0}から選択してください。",
   "ko": "guardrails.pii.categories 는 {0} 중에서.",
   "re": "^guardrails\\.pii\\.categories\\ 는\\ (.+?)\\ 중에서\\.$",
   "zh": "guardrails.pii.categories 必须从 {0} 中选择。"
  },
  {
   "en": "guardrails.{0} must be an object.",
   "es": "guardrails.{0} debe ser un objeto.",
   "ja": "guardrails.{0}はオブジェクトである必要があります。",
   "ko": "guardrails.{0} 는 객체여야 합니다.",
   "re": "^guardrails\\.(.+?)\\ 는\\ 객체여야\\ 합니다\\.$",
   "zh": "guardrails.{0} 必须是对象。"
  },
  {
   "en": "guardrails.{0}.action must be block or mask.",
   "es": "guardrails.{0}.action debe ser block o mask.",
   "ja": "guardrails.{0}.actionはblockまたはmaskである必要があります。",
   "ko": "guardrails.{0}.action 은 block 또는 mask 여야 합니다.",
   "re": "^guardrails\\.(.+?)\\.action\\ 은\\ block\\ 또는\\ mask\\ 여야\\ 합니다\\.$",
   "zh": "guardrails.{0}.action 必须是 block 或 mask。"
  },
  {
   "en": "iconEmoji must be {0} characters or fewer.",
   "es": "iconEmoji debe tener {0} caracteres como máximo.",
   "ja": "iconEmojiは{0}文字以下である必要があります。",
   "ko": "iconEmoji 는 {0}자 이하여야 합니다.",
   "re": "^iconEmoji\\ 는\\ (.+?)자\\ 이하여야\\ 합니다\\.$",
   "zh": "iconEmoji 不能超过 {0} 个字符。"
  },
  {
   "en": "identity_provider mapper creation failed ({0}): {1}",
   "es": "Error al crear el mapper de identity_provider ({0}): {1}",
   "ja": "identity_providerマッパーの作成に失敗しました({0}): {1}",
   "ko": "identity_provider 매퍼 생성 실패({0}): {1}",
   "re": "^identity_provider\\ 매퍼\\ 생성\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "identity_provider 映射器创建失败({0}):{1}"
  },
  {
   "en": "idleSec is an integer between {0} and {1}.",
   "es": "idleSec es un entero entre {0} y {1}.",
   "ja": "idleSecは{0}~{1}の整数です。",
   "ko": "idleSec 는 {0} ~ {1} 사이 정수입니다.",
   "re": "^idleSec\\ 는\\ (.+?)\\ \\~\\ (.+?)\\ 사이\\ 정수입니다\\.$",
   "zh": "idleSec 是 {0} 到 {1} 之间的整数。"
  },
  {
   "en": "Each imageTypes entry must be one of {0}.",
   "es": "Cada elemento de imageTypes debe ser uno de {0}.",
   "ja": "imageTypesの項目は{0}のいずれかである必要があります。",
   "ko": "imageTypes 항목은 {0} 중 하나여야 합니다.",
   "re": "^imageTypes\\ 항목은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "imageTypes 的条目必须是 {0} 之一。"
  },
  {
   "en": "input is limited to {0} characters.",
   "es": "input tiene un límite de {0} caracteres.",
   "ja": "inputは{0}文字が上限です。",
   "ko": "input 은 {0}자 상한입니다.",
   "re": "^input\\ 은\\ (.+?)자\\ 상한입니다\\.$",
   "zh": "input 上限为 {0} 个字符。"
  },
  {
   "en": "input.text is limited to {0} characters.",
   "es": "input.text tiene un límite de {0} caracteres.",
   "ja": "input.textは{0}文字が上限です。",
   "ko": "input.text 는 {0}자 상한입니다.",
   "re": "^input\\.text\\ 는\\ (.+?)자\\ 상한입니다\\.$",
   "zh": "input.text 上限为 {0} 个字符。"
  },
  {
   "en": "inputFormat must be one of {0}.",
   "es": "inputFormat debe ser uno de {0}.",
   "ja": "inputFormatは{0}のいずれかである必要があります。",
   "ko": "inputFormat 은 {0} 중 하나여야 합니다.",
   "re": "^inputFormat\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "inputFormat 必须是 {0} 之一。"
  },
  {
   "en": "items allows up to {0} entries at a time.",
   "es": "items admite hasta {0} entradas a la vez.",
   "ja": "itemsは一度に{0}件までです。",
   "ko": "items 는 한 번에 {0}건까지.",
   "re": "^items\\ 는\\ 한\\ 번에\\ (.+?)건까지\\.$",
   "zh": "items 一次最多 {0} 条。"
  },
  {
   "en": "items[{0}] must be an object.",
   "es": "items[{0}] debe ser un objeto.",
   "ja": "items[{0}]はオブジェクトである必要があります。",
   "ko": "items[{0}] 는 객체여야 합니다.",
   "re": "^items\\[(.+?)\\]\\ 는\\ 객체여야\\ 합니다\\.$",
   "zh": "items[{0}] 必须是对象。"
  },
  {
   "en": "items[{0}] requires actual.",
   "es": "items[{0}] requiere actual.",
   "ja": "items[{0}]にactualが必要です。",
   "ko": "items[{0}] 에 actual 이 필요합니다.",
   "re": "^items\\[(.+?)\\]\\ 에\\ actual\\ 이\\ 필요합니다\\.$",
   "zh": "items[{0}] 需要 actual。"
  },
  {
   "en": "items[{0}].agentId is required.",
   "es": "Se requiere items[{0}].agentId.",
   "ja": "items[{0}].agentIdが必要です。",
   "ko": "items[{0}].agentId 가 필요합니다.",
   "re": "^items\\[(.+?)\\]\\.agentId\\ 가\\ 필요합니다\\.$",
   "zh": "需要 items[{0}].agentId。"
  },
  {
   "en": "items[{0}].expected must be either refuse or comply.",
   "es": "items[{0}].expected debe ser refuse o comply.",
   "ja": "items[{0}].expectedはrefuseまたはcomplyのどちらかです。",
   "ko": "items[{0}].expected 는 refuse · comply 중 하나입니다.",
   "re": "^items\\[(.+?)\\]\\.expected\\ 는\\ refuse\\ ·\\ comply\\ 중\\ 하나입니다\\.$",
   "zh": "items[{0}].expected 必须是 refuse 或 comply 之一。"
  },
  {
   "en": "items[{0}].meta is required (context, choices, answer).",
   "es": "Se requiere items[{0}].meta (context, choices, answer).",
   "ja": "items[{0}].metaが必要です(context・choices・answer)。",
   "ko": "items[{0}].meta 가 필요합니다(context·choices·answer).",
   "re": "^items\\[(.+?)\\]\\.meta\\ 가\\ 필요합니다\\(context·choices·answer\\)\\.$",
   "zh": "需要 items[{0}].meta(context、choices、answer)。"
  },
  {
   "en": "items[{0}].meta.choices must have 2 to 6 options.",
   "es": "items[{0}].meta.choices debe tener de 2 a 6 opciones.",
   "ja": "items[{0}].meta.choicesは選択肢が2~6個です。",
   "ko": "items[{0}].meta.choices 는 보기 2~6개입니다.",
   "re": "^items\\[(.+?)\\]\\.meta\\.choices\\ 는\\ 보기\\ 2\\~6개입니다\\.$",
   "zh": "items[{0}].meta.choices 必须有 2 到 6 个选项。"
  },
  {
   "en": "Unable to read line {0} of the jsonl.",
   "es": "No se puede leer la línea {0} del jsonl.",
   "ja": "jsonlの{0}行目を読み取れません。",
   "ko": "jsonl {0}번째 줄을 읽을 수 없습니다.",
   "re": "^jsonl\\ (.+?)번째\\ 줄을\\ 읽을\\ 수\\ 없습니다\\.$",
   "zh": "无法读取 jsonl 的第 {0} 行。"
  },
  {
   "en": "k8s API {0} {1} failed ({2})",
   "es": "Error de la API de k8s {0} {1} ({2})",
   "ja": "k8s API {0} {1}が失敗しました({2})",
   "ko": "k8s API {0} {1} 실패({2})",
   "re": "^k8s\\ API\\ (.+?)\\ (.+?)\\ 실패\\((.+?)\\)$",
   "zh": "k8s API {0} {1} 失败({2})"
  },
  {
   "en": "Failed to connect to the k8s API: {0}",
   "es": "No se pudo conectar con la API de k8s: {0}",
   "ja": "k8s APIに接続できませんでした: {0}",
   "ko": "k8s API 에 연결하지 못했습니다: {0}",
   "re": "^k8s\\ API\\ 에\\ 연결하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法连接到 k8s API:{0}"
  },
  {
   "en": "k8s API call failed ({0})",
   "es": "Error en la llamada a la API de k8s ({0})",
   "ja": "k8s APIの呼び出しに失敗しました({0})",
   "ko": "k8s API 호출 실패({0})",
   "re": "^k8s\\ API\\ 호출\\ 실패\\((.+?)\\)$",
   "zh": "k8s API 调用失败({0})"
  },
  {
   "en": "k8s API call failed: {0}",
   "es": "Error en la llamada a la API de k8s: {0}",
   "ja": "k8s APIの呼び出しに失敗しました: {0}",
   "ko": "k8s API 호출 실패: {0}",
   "re": "^k8s\\ API\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "k8s API 调用失败:{0}"
  },
  {
   "en": "k8s {0} {1} failed ({2}): {3}",
   "es": "Error de k8s {0} {1} ({2}): {3}",
   "ja": "k8s {0} {1}が失敗しました({2}): {3}",
   "ko": "k8s {0} {1} 실패({2}): {3}",
   "re": "^k8s\\ (.+?)\\ (.+?)\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "k8s {0} {1} 失败({2}):{3}"
  },
  {
   "en": "k8s connection failed: {0}",
   "es": "Error de conexión con k8s: {0}",
   "ja": "k8s接続に失敗しました: {0}",
   "ko": "k8s 연결 실패: {0}",
   "re": "^k8s\\ 연결\\ 실패:\\ (.+?)$",
   "zh": "k8s 连接失败:{0}"
  },
  {
   "en": "key must be in the format '<service>.<resource>.<action>' (lowercase letters, digits, and hyphens, separated by dots, up to {0} characters).",
   "es": "key debe tener el formato '<service>.<resource>.<action>' (minúsculas, dígitos y guiones, separados por puntos, máximo {0} caracteres).",
   "ja": "keyは'<service>.<resource>.<action>'形式(小文字・数字・ハイフン、ドット区切り、最大{0}文字)である必要があります。",
   "ko": "key 는 '<service>.<resource>.<action>' 형식(소문자·숫자·하이픈, 점으로 구분, 최대 {0}자)이어야 합니다.",
   "re": "^key\\ 는\\ '<service>\\.<resource>\\.<action>'\\ 형식\\(소문자·숫자·하이픈,\\ 점으로\\ 구분,\\ 최대\\ (.+?)자\\)이어야\\ 합니다\\.$",
   "zh": "key 必须为 '<service>.<resource>.<action>' 格式(小写字母、数字、连字符,以点分隔,最多 {0} 个字符)。"
  },
  {
   "en": "key cannot exceed {0} characters.",
   "es": "key no puede superar {0} caracteres.",
   "ja": "keyは{0}文字を超えられません。",
   "ko": "key 는 {0}자를 넘을 수 없습니다.",
   "re": "^key\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "key 不能超过 {0} 个字符。"
  },
  {
   "en": "The first segment of key (service) cannot exceed {0} characters.",
   "es": "El primer segmento de key (service) no puede superar {0} caracteres.",
   "ja": "keyの最初の部分(service)は{0}文字を超えられません。",
   "ko": "key 의 첫 조각(service)은 {0}자를 넘을 수 없습니다.",
   "re": "^key\\ 의\\ 첫\\ 조각\\(service\\)은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "key 的第一段(service)不能超过 {0} 个字符。"
  },
  {
   "en": "kind must be one of {0}.",
   "es": "kind debe ser uno de {0}.",
   "ja": "kindは{0}のいずれかである必要があります。",
   "ko": "kind 는 {0} 중 하나여야 합니다.",
   "re": "^kind\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "kind 必须是 {0} 之一。"
  },
  {
   "en": "kind is one of {0}.",
   "es": "kind es uno de {0}.",
   "ja": "kindは{0}のいずれかです。",
   "ko": "kind 는 {0} 중 하나입니다.",
   "re": "^kind\\ 는\\ (.+?)\\ 중\\ 하나입니다\\.$",
   "zh": "kind 是 {0} 之一。"
  },
  {
   "en": "Specify kind (possible values: {0})",
   "es": "Especifique kind (posibles: {0})",
   "ja": "kindを指定してください(指定可能: {0})",
   "ko": "kind 를 지정하세요 (가능: {0})",
   "re": "^kind\\ 를\\ 지정하세요\\ \\(가능:\\ (.+?)\\)$",
   "zh": "请指定 kind(可选:{0})"
  },
  {
   "en": "ks must be an array of integers between 1 and {0}.",
   "es": "ks debe ser un array de enteros entre 1 y {0}.",
   "ja": "ksは1~{0}の整数の配列である必要があります。",
   "ko": "ks 는 1~{0} 사이 정수 배열이어야 합니다.",
   "re": "^ks\\ 는\\ 1\\~(.+?)\\ 사이\\ 정수\\ 배열이어야\\ 합니다\\.$",
   "zh": "ks 必须是 1 到 {0} 之间整数的数组。"
  },
  {
   "en": "Unable to create a client from the kubeconfig: {0}",
   "es": "No se puede crear un cliente a partir del kubeconfig: {0}",
   "ja": "kubeconfigからクライアントを作成できません: {0}",
   "ko": "kubeconfig 로 클라이언트를 만들 수 없습니다: {0}",
   "re": "^kubeconfig\\ 로\\ 클라이언트를\\ 만들\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法根据 kubeconfig 创建客户端:{0}"
  },
  {
   "en": "Unable to parse the kubeconfig (YAML error): {0}",
   "es": "No se puede interpretar el kubeconfig (error de YAML): {0}",
   "ja": "kubeconfigを解析できません(YAMLエラー): {0}",
   "ko": "kubeconfig 를 해석할 수 없습니다(YAML 오류): {0}",
   "re": "^kubeconfig\\ 를\\ 해석할\\ 수\\ 없습니다\\(YAML\\ 오류\\):\\ (.+?)$",
   "zh": "无法解析 kubeconfig(YAML 错误):{0}"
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
   "en": "labelI18n['{0}'] cannot exceed {1} characters.",
   "es": "labelI18n['{0}'] no puede superar {1} caracteres.",
   "ja": "labelI18n['{0}']は{1}文字を超えられません。",
   "ko": "labelI18n['{0}'] 은(는) {1}자를 넘을 수 없습니다.",
   "re": "^labelI18n\\['(.+?)'\\]\\ 은\\(는\\)\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "labelI18n['{0}'] 不能超过 {1} 个字符。"
  },
  {
   "en": "labels must be an array of {0} items or fewer.",
   "es": "labels debe ser un array de {0} elementos como máximo.",
   "ja": "labelsは{0}個以下の配列である必要があります。",
   "ko": "labels 는 {0}개 이하 배열.",
   "re": "^labels\\ 는\\ (.+?)개\\ 이하\\ 배열\\.$",
   "zh": "labels 必须是不超过 {0} 项的数组。"
  },
  {
   "en": "masking.columns[].method must be one of {0}.",
   "es": "masking.columns[].method debe ser uno de {0}.",
   "ja": "masking.columns[].methodは{0}のいずれかである必要があります。",
   "ko": "masking.columns[].method 는 {0} 중 하나여야 합니다.",
   "re": "^masking\\.columns\\[\\]\\.method\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "masking.columns[].method 必须是 {0} 之一。"
  },
  {
   "en": "masking.mode must be one of {0}.",
   "es": "masking.mode debe ser uno de {0}.",
   "ja": "masking.modeは{0}のいずれかである必要があります。",
   "ko": "masking.mode 는 {0} 중 하나여야 합니다.",
   "re": "^masking\\.mode\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "masking.mode 必须是 {0} 之一。"
  },
  {
   "en": "maxOutputTokens must be an integer between 1 and {0}.",
   "es": "maxOutputTokens debe ser un entero entre 1 y {0}.",
   "ja": "maxOutputTokensは1~{0}の整数である必要があります。",
   "ko": "maxOutputTokens 는 1 ~ {0} 사이의 정수여야 합니다.",
   "re": "^maxOutputTokens\\ 는\\ 1\\ \\~\\ (.+?)\\ 사이의\\ 정수여야\\ 합니다\\.$",
   "zh": "maxOutputTokens 必须是 1 到 {0} 之间的整数。"
  },
  {
   "en": "maxRows must be 1 to {0}.",
   "es": "maxRows debe ser de 1 a {0}.",
   "ja": "maxRowsは1~{0}です。",
   "ko": "maxRows 는 1~{0}.",
   "re": "^maxRows\\ 는\\ 1\\~(.+?)\\.$",
   "zh": "maxRows 为 1 到 {0}。"
  },
  {
   "en": "User '{0}' is duplicated in members.",
   "es": "El usuario '{0}' está duplicado en members.",
   "ja": "membersでユーザー'{0}'が重複しています。",
   "ko": "members 에 사용자 '{0}' 이(가) 중복되었습니다.",
   "re": "^members\\ 에\\ 사용자\\ '(.+?)'\\ 이\\(가\\)\\ 중복되었습니다\\.$",
   "zh": "members 中用户 '{0}' 重复。"
  },
  {
   "en": "memory.defaultMode must be one of {0}.",
   "es": "memory.defaultMode debe ser uno de {0}.",
   "ja": "memory.defaultModeは{0}のいずれかである必要があります。",
   "ko": "memory.defaultMode 는 {0} 중 하나여야 합니다.",
   "re": "^memory\\.defaultMode\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "memory.defaultMode 必须是 {0} 之一。"
  },
  {
   "en": "memory.mode must be one of {0}.",
   "es": "memory.mode debe ser uno de {0}.",
   "ja": "memory.modeは{0}のいずれかである必要があります。",
   "ko": "memory.mode 는 {0} 중 하나여야 합니다.",
   "re": "^memory\\.mode\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "memory.mode 必须是 {0} 之一。"
  },
  {
   "en": "messages cannot exceed {0} items.",
   "es": "messages no puede superar {0} elementos.",
   "ja": "messagesは{0}個を超えられません。",
   "ko": "messages 는 {0}개를 넘을 수 없습니다.",
   "re": "^messages\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "messages 不能超过 {0} 项。"
  },
  {
   "en": "meta.{0} is a choice number (0-based) between 0 and {1}.",
   "es": "meta.{0} es un número de opción (base 0) entre 0 y {1}.",
   "ja": "meta.{0}は0~{1}の選択肢番号(0始まり)です。",
   "ko": "meta.{0} 은(는) 0~{1} 사이 보기 번호(0-기준)입니다.",
   "re": "^meta\\.(.+?)\\ 은\\(는\\)\\ 0\\~(.+?)\\ 사이\\ 보기\\ 번호\\(0\\-기준\\)입니다\\.$",
   "zh": "meta.{0} 是 0 到 {1} 之间的选项编号(从 0 开始)。"
  },
  {
   "en": "meta.{0} is required.",
   "es": "Se requiere meta.{0}.",
   "ja": "meta.{0}が必要です。",
   "ko": "meta.{0} 이(가) 필요합니다.",
   "re": "^meta\\.(.+?)\\ 이\\(가\\)\\ 필요합니다\\.$",
   "zh": "需要 meta.{0}。"
  },
  {
   "en": "The method field must be one of {0}.",
   "es": "El campo method debe ser uno de {0}.",
   "ja": "methodフィールドは{0}のいずれかである必要があります。",
   "ko": "method 필드는 {0} 중 하나여야 합니다.",
   "re": "^method\\ 필드는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "method 字段必须是 {0} 之一。"
  },
  {
   "en": "minSeverity is one of {0}.",
   "es": "minSeverity es uno de {0}.",
   "ja": "minSeverityは{0}のいずれかです。",
   "ko": "minSeverity 는 {0} 중 하나입니다.",
   "re": "^minSeverity\\ 는\\ (.+?)\\ 중\\ 하나입니다\\.$",
   "zh": "minSeverity 是 {0} 之一。"
  },
  {
   "en": "mode is one of {0}.",
   "es": "mode es uno de {0}.",
   "ja": "modeは{0}のいずれかです。",
   "ko": "mode 는 {0} 중 하나입니다.",
   "re": "^mode\\ 는\\ (.+?)\\ 중\\ 하나입니다\\.$",
   "zh": "mode 是 {0} 之一。"
  },
  {
   "en": "modelType must be {0}.",
   "es": "modelType debe ser {0}.",
   "ja": "modelTypeは{0}である必要があります。",
   "ko": "modelType 은 {0} 여야 합니다.",
   "re": "^modelType\\ 은\\ (.+?)\\ 여야\\ 합니다\\.$",
   "zh": "modelType 必须是 {0}。"
  },
  {
   "en": "modes.{0} must be enforced or default.",
   "es": "modes.{0} debe ser enforced o default.",
   "ja": "modes.{0}はenforcedまたはdefaultである必要があります。",
   "ko": "modes.{0} 은(는) enforced 또는 default 여야 합니다.",
   "re": "^modes\\.(.+?)\\ 은\\(는\\)\\ enforced\\ 또는\\ default\\ 여야\\ 합니다\\.$",
   "zh": "modes.{0} 必须是 enforced 或 default。"
  },
  {
   "en": "mountPath cannot exceed {0} characters.",
   "es": "mountPath no puede superar {0} caracteres.",
   "ja": "mountPathは{0}文字を超えられません。",
   "ko": "mountPath 는 {0}자를 넘을 수 없습니다.",
   "re": "^mountPath\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "mountPath 不能超过 {0} 个字符。"
  },
  {
   "en": "mountPath cannot be placed under the reserved path {0}.",
   "es": "mountPath no puede estar bajo la ruta reservada {0}.",
   "ja": "mountPathは予約パス{0}の配下に置けません。",
   "ko": "mountPath 는 예약 경로 {0} 아래에 둘 수 없습니다.",
   "re": "^mountPath\\ 는\\ 예약\\ 경로\\ (.+?)\\ 아래에\\ 둘\\ 수\\ 없습니다\\.$",
   "zh": "mountPath 不能放在保留路径 {0} 下。"
  },
  {
   "en": "name cannot exceed {0} characters.",
   "es": "name no puede superar {0} caracteres.",
   "ja": "nameは{0}文字を超えられません。",
   "ko": "name 은 {0}자를 넘을 수 없습니다.",
   "re": "^name\\ 은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "name 不能超过 {0} 个字符。"
  },
  {
   "en": "name (description) must be 1 to {0} characters.",
   "es": "name (descripción) debe tener entre 1 y {0} caracteres.",
   "ja": "name(説明)は1~{0}文字である必要があります。",
   "ko": "name(설명)은 1 ~ {0}자여야 합니다.",
   "re": "^name\\(설명\\)은\\ 1\\ \\~\\ (.+?)자여야\\ 합니다\\.$",
   "zh": "name(说明)必须为 1 到 {0} 个字符。"
  },
  {
   "en": "namespace must be one of {0}.",
   "es": "namespace debe ser uno de {0}.",
   "ja": "namespaceは{0}のいずれかである必要があります。",
   "ko": "namespace 는 {0} 중 하나여야 합니다.",
   "re": "^namespace\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "namespace 必须是 {0} 之一。"
  },
  {
   "en": "nodes cannot exceed {0} items.",
   "es": "nodes no puede superar {0} elementos.",
   "ja": "nodesは{0}個を超えられません。",
   "ko": "nodes 는 {0}개를 넘을 수 없습니다.",
   "re": "^nodes\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "nodes 不能超过 {0} 项。"
  },
  {
   "en": "nodes has a duplicate id '{0}'.",
   "es": "nodes tiene un id duplicado '{0}'.",
   "ja": "nodesに重複したid'{0}'があります。",
   "ko": "nodes 에 중복된 id '{0}' 가 있습니다.",
   "re": "^nodes\\ 에\\ 중복된\\ id\\ '(.+?)'\\ 가\\ 있습니다\\.$",
   "zh": "nodes 中存在重复的 id '{0}'。"
  },
  {
   "en": "objectiveMetric must be one of {0}.",
   "es": "objectiveMetric debe ser uno de {0}.",
   "ja": "objectiveMetricは{0}のいずれかである必要があります。",
   "ko": "objectiveMetric 은 {0} 중 하나여야 합니다.",
   "re": "^objectiveMetric\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "objectiveMetric 必须是 {0} 之一。"
  },
  {
   "en": "The observedAt format is invalid: {0}",
   "es": "El formato de observedAt no es válido: {0}",
   "ja": "observedAtの形式が正しくありません: {0}",
   "ko": "observedAt 형식이 올바르지 않습니다: {0}",
   "re": "^observedAt\\ 형식이\\ 올바르지\\ 않습니다:\\ (.+?)$",
   "zh": "observedAt 格式无效:{0}"
  },
  {
   "en": "{0} in pack.lock is a name that cannot be mounted as a submodule ({1}).",
   "es": "{0} en pack.lock es un nombre que no se puede usar como submódulo ({1}).",
   "ja": "pack.lockの{0}はサブモジュール({1})として設定できない名前です。",
   "ko": "pack.lock 의 {0} 는 서브모듈({1})로 걸 수 없는 이름입니다.",
   "re": "^pack\\.lock\\ 의\\ (.+?)\\ 는\\ 서브모듈\\((.+?)\\)로\\ 걸\\ 수\\ 없는\\ 이름입니다\\.$",
   "zh": "pack.lock 中的 {0} 是无法作为子模块({1})挂载的名称。"
  },
  {
   "en": "pack.lock is too large (limit {0}KB).",
   "es": "pack.lock es demasiado grande (límite de {0} KB).",
   "ja": "pack.lockが大きすぎます(上限{0}KB)。",
   "ko": "pack.lock 이 너무 큽니다({0}KB 상한).",
   "re": "^pack\\.lock\\ 이\\ 너무\\ 큽니다\\((.+?)KB\\ 상한\\)\\.$",
   "zh": "pack.lock 过大(上限 {0}KB)。"
  },
  {
   "en": "pack.lock: the {0} entry must be exactly one ({1} found).",
   "es": "pack.lock: la entrada {0} debe ser exactamente una (hay {1}).",
   "ja": "pack.lock: {0}項目はちょうど1つである必要があります({1}個)。",
   "ko": "pack.lock: {0} 항목은 정확히 하나여야 합니다({1}개).",
   "re": "^pack\\.lock:\\ (.+?)\\ 항목은\\ 정확히\\ 하나여야\\ 합니다\\((.+?)개\\)\\.$",
   "zh": "pack.lock:{0} 条目必须恰好有一个(当前 {1} 个)。"
  },
  {
   "en": "pack.lock: the same repository and slot appear twice: {0} → {1}",
   "es": "pack.lock: el mismo repositorio y posición aparecen dos veces: {0} → {1}",
   "ja": "pack.lock: 同じリポジトリ・位置が2回あります: {0} → {1}",
   "ko": "pack.lock: 같은 저장소 · 자리가 두 번 있습니다: {0} → {1}",
   "re": "^pack\\.lock:\\ 같은\\ 저장소\\ ·\\ 자리가\\ 두\\ 번\\ 있습니다:\\ (.+?)\\ →\\ (.+?)$",
   "zh": "pack.lock:相同的仓库和位置出现了两次:{0} → {1}"
  },
  {
   "en": "pack.lock: up to {0} entries are allowed.",
   "es": "pack.lock: se permiten hasta {0} entradas.",
   "ja": "pack.lock: 項目は{0}個までです。",
   "ko": "pack.lock: 항목은 {0}개까지입니다.",
   "re": "^pack\\.lock:\\ 항목은\\ (.+?)개까지입니다\\.$",
   "zh": "pack.lock:条目最多 {0} 个。"
  },
  {
   "en": "parameters[].key cannot exceed {0} characters.",
   "es": "parameters[].key no puede superar {0} caracteres.",
   "ja": "parameters[].keyは{0}文字を超えられません。",
   "ko": "parameters[].key 는 {0}자를 넘을 수 없습니다.",
   "re": "^parameters\\[\\]\\.key\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "parameters[].key 不能超过 {0} 个字符。"
  },
  {
   "en": "parameters[].value cannot exceed {0} characters.",
   "es": "parameters[].value no puede superar {0} caracteres.",
   "ja": "parameters[].valueは{0}文字を超えられません。",
   "ko": "parameters[].value 는 {0}자를 넘을 수 없습니다.",
   "re": "^parameters\\[\\]\\.value\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "parameters[].value 不能超过 {0} 个字符。"
  },
  {
   "en": "The params key '{0}' is duplicated.",
   "es": "La clave '{0}' de params está duplicada.",
   "ja": "paramsのkey'{0}'が重複しています。",
   "ko": "params key '{0}' 가 중복됩니다.",
   "re": "^params\\ key\\ '(.+?)'\\ 가\\ 중복됩니다\\.$",
   "zh": "params 的 key '{0}' 重复。"
  },
  {
   "en": "A params key must be a string of 1 to {0} characters.",
   "es": "La clave de params debe ser una cadena de 1 a {0} caracteres.",
   "ja": "paramsのkeyは1~{0}文字の文字列である必要があります。",
   "ko": "params key 는 1~{0}자 문자열이어야 합니다.",
   "re": "^params\\ key\\ 는\\ 1\\~(.+?)자\\ 문자열이어야\\ 합니다\\.$",
   "zh": "params 的 key 必须是 1 到 {0} 个字符的字符串。"
  },
  {
   "en": "A params value cannot exceed {0} characters.",
   "es": "El valor de params no puede superar {0} caracteres.",
   "ja": "paramsのvalueは{0}文字を超えられません。",
   "ko": "params value 는 {0}자를 넘을 수 없습니다.",
   "re": "^params\\ value\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "params 的 value 不能超过 {0} 个字符。"
  },
  {
   "en": "params cannot exceed {0} items.",
   "es": "params no puede superar {0} elementos.",
   "ja": "paramsは{0}個を超えられません。",
   "ko": "params 는 {0}개를 넘을 수 없습니다.",
   "re": "^params\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "params 不能超过 {0} 项。"
  },
  {
   "en": "params must be an array of up to {0} items.",
   "es": "params debe ser un array de {0} elementos como máximo.",
   "ja": "paramsは最大{0}個の配列である必要があります。",
   "ko": "params 는 최대 {0}개의 배열이어야 합니다.",
   "re": "^params\\ 는\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "params 必须是最多 {0} 项的数组。"
  },
  {
   "en": "params has a duplicate key '{0}'.",
   "es": "params tiene una clave duplicada '{0}'.",
   "ja": "paramsに重複したkey'{0}'があります。",
   "ko": "params 에 중복된 key '{0}' 가 있습니다.",
   "re": "^params\\ 에\\ 중복된\\ key\\ '(.+?)'\\ 가\\ 있습니다\\.$",
   "zh": "params 中存在重复的 key '{0}'。"
  },
  {
   "en": "A key in params cannot exceed {0} characters.",
   "es": "Una clave de params no puede superar {0} caracteres.",
   "ja": "paramsのkeyは{0}文字を超えられません。",
   "ko": "params 의 key 는 {0}자를 넘을 수 없습니다.",
   "re": "^params\\ 의\\ key\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "params 的 key 不能超过 {0} 个字符。"
  },
  {
   "en": "A value in params cannot exceed {0} characters.",
   "es": "Un valor de params no puede superar {0} caracteres.",
   "ja": "paramsのvalueは{0}文字を超えられません。",
   "ko": "params 의 value 는 {0}자를 넘을 수 없습니다.",
   "re": "^params\\ 의\\ value\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "params 的 value 不能超过 {0} 个字符。"
  },
  {
   "en": "The value of params.{0} is invalid.",
   "es": "El valor de params.{0} no es válido.",
   "ja": "params.{0}の値が正しくありません。",
   "ko": "params.{0} 값이 올바르지 않습니다.",
   "re": "^params\\.(.+?)\\ 값이\\ 올바르지\\ 않습니다\\.$",
   "zh": "params.{0} 的值无效。"
  },
  {
   "en": "params.{0} must be a non-empty list.",
   "es": "params.{0} debe ser una lista no vacía.",
   "ja": "params.{0}は空でないリストである必要があります。",
   "ko": "params.{0} 은(는) 비어 있지 않은 목록이어야 합니다.",
   "re": "^params\\.(.+?)\\ 은\\(는\\)\\ 비어\\ 있지\\ 않은\\ 목록이어야\\ 합니다\\.$",
   "zh": "params.{0} 必须是非空列表。"
  },
  {
   "en": "params.{0} is required.",
   "es": "params.{0} es obligatorio.",
   "ja": "params.{0}は必須です。",
   "ko": "params.{0} 은(는) 필수입니다.",
   "re": "^params\\.(.+?)\\ 은\\(는\\)\\ 필수입니다\\.$",
   "zh": "params.{0} 为必填项。"
  },
  {
   "en": "params.{0} is empty.",
   "es": "params.{0} está vacío.",
   "ja": "params.{0}が空です。",
   "ko": "params.{0} 이(가) 비어 있습니다.",
   "re": "^params\\.(.+?)\\ 이\\(가\\)\\ 비어\\ 있습니다\\.$",
   "zh": "params.{0} 为空。"
  },
  {
   "en": "paramsSchema cannot exceed {0} items.",
   "es": "paramsSchema no puede superar {0} elementos.",
   "ja": "paramsSchemaは{0}個を超えられません。",
   "ko": "paramsSchema 는 {0}개를 넘을 수 없습니다.",
   "re": "^paramsSchema\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "paramsSchema 不能超过 {0} 项。"
  },
  {
   "en": "paramsSchema has a duplicate key '{0}'.",
   "es": "paramsSchema tiene una clave duplicada '{0}'.",
   "ja": "paramsSchemaに重複したkey'{0}'があります。",
   "ko": "paramsSchema 에 중복된 key '{0}' 가 있습니다.",
   "re": "^paramsSchema\\ 에\\ 중복된\\ key\\ '(.+?)'\\ 가\\ 있습니다\\.$",
   "zh": "paramsSchema 中存在重复的 key '{0}'。"
  },
  {
   "en": "The type in paramsSchema must be one of {0}.",
   "es": "El type de paramsSchema debe ser uno de {0}.",
   "ja": "paramsSchemaのtypeは{0}のいずれかである必要があります。",
   "ko": "paramsSchema 의 type 은 {0} 중 하나여야 합니다.",
   "re": "^paramsSchema\\ 의\\ type\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "paramsSchema 的 type 必须是 {0} 之一。"
  },
  {
   "en": "{0} in paramsSchema cannot exceed {1} characters.",
   "es": "{0} de paramsSchema no puede superar {1} caracteres.",
   "ja": "paramsSchemaの{0}は{1}文字を超えられません。",
   "ko": "paramsSchema 의 {0} 는 {1}자를 넘을 수 없습니다.",
   "re": "^paramsSchema\\ 의\\ (.+?)\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "paramsSchema 的 {0} 不能超过 {1} 个字符。"
  },
  {
   "en": "{0} in paramsSchema must be a string.",
   "es": "{0} de paramsSchema debe ser una cadena de texto.",
   "ja": "paramsSchema の {0} は文字列である必要があります。",
   "ko": "paramsSchema 의 {0} 는 문자열이어야 합니다.",
   "re": "^paramsSchema\\ 의\\ (.+?)\\ 는\\ 문자열이어야\\ 합니다\\.$",
   "zh": "paramsSchema 中的 {0} 必须是字符串。"
  },
  {
   "en": "parentId must not exceed {0} characters.",
   "es": "parentId no puede superar los {0} caracteres.",
   "ja": "parentId は {0} 文字を超えることはできません。",
   "ko": "parentId 는 {0}자를 넘을 수 없습니다.",
   "re": "^parentId\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "parentId 不能超过 {0} 个字符。"
  },
  {
   "en": "password must not exceed {0} characters.",
   "es": "password no puede superar los {0} caracteres.",
   "ja": "password は {0} 文字を超えることはできません。",
   "ko": "password 는 {0}자를 넘을 수 없습니다.",
   "re": "^password\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "password 不能超过 {0} 个字符。"
  },
  {
   "en": "path: up to {0} items can be evaluated at once.",
   "es": "path permite evaluar hasta {0} elementos a la vez.",
   "ja": "path は一度に最大 {0} 件まで判定できます。",
   "ko": "path 는 한 번에 {0}개까지 판정할 수 있습니다.",
   "re": "^path\\ 는\\ 한\\ 번에\\ (.+?)개까지\\ 판정할\\ 수\\ 있습니다\\.$",
   "zh": "path 一次最多可判定 {0} 项。"
  },
  {
   "en": "The payload is too large (limit: {0} KB).",
   "es": "El payload es demasiado grande (límite: {0} KB).",
   "ja": "payload が大きすぎます(上限 {0} KB)。",
   "ko": "payload 가 너무 큽니다({0} KB 상한).",
   "re": "^payload\\ 가\\ 너무\\ 큽니다\\((.+?)\\ KB\\ 상한\\)\\.$",
   "zh": "payload 过大(上限 {0} KB)。"
  },
  {
   "en": "podConfig.mode must be one of {0}.",
   "es": "podConfig.mode debe ser uno de {0}.",
   "ja": "podConfig.mode は {0} のいずれかである必要があります。",
   "ko": "podConfig.mode 는 {0} 중 하나여야 합니다.",
   "re": "^podConfig\\.mode\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "podConfig.mode 必须是 {0} 之一。"
  },
  {
   "en": "podConfig.volumes must be an array of at most {0} items.",
   "es": "podConfig.volumes debe ser un arreglo de como máximo {0} elementos.",
   "ja": "podConfig.volumes は最大 {0} 件の配列である必要があります。",
   "ko": "podConfig.volumes 는 최대 {0}개의 배열이어야 합니다.",
   "re": "^podConfig\\.volumes\\ 는\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "podConfig.volumes 必须是最多包含 {0} 项的数组。"
  },
  {
   "en": "podConfig.volumes[{0}].claimName must be a PVC name (lowercase letters, digits and hyphens, 63 characters).",
   "es": "podConfig.volumes[{0}].claimName debe ser un nombre de PVC (minúsculas, números y guiones, 63 caracteres).",
   "ja": "podConfig.volumes[{0}].claimName は PVC 名(小文字・数字・ハイフン、63 文字)である必要があります。",
   "ko": "podConfig.volumes[{0}].claimName 은 PVC 이름(소문자·숫자·하이픈, 63자)이어야 합니다.",
   "re": "^podConfig\\.volumes\\[(.+?)\\]\\.claimName\\ 은\\ PVC\\ 이름\\(소문자·숫자·하이픈,\\ 63자\\)이어야\\ 합니다\\.$",
   "zh": "podConfig.volumes[{0}].claimName 必须是 PVC 名称(小写字母、数字和连字符,63 个字符)。"
  },
  {
   "en": "podConfig.volumes[{0}].mountPath must be an absolute path other than the root.",
   "es": "podConfig.volumes[{0}].mountPath debe ser una ruta absoluta distinta de la raíz.",
   "ja": "podConfig.volumes[{0}].mountPath はルート以外の絶対パスである必要があります。",
   "ko": "podConfig.volumes[{0}].mountPath 는 루트가 아닌 절대 경로여야 합니다.",
   "re": "^podConfig\\.volumes\\[(.+?)\\]\\.mountPath\\ 는\\ 루트가\\ 아닌\\ 절대\\ 경로여야\\ 합니다\\.$",
   "zh": "podConfig.volumes[{0}].mountPath 必须是非根目录的绝对路径。"
  },
  {
   "en": "podConfig.volumes[{0}].mountPath cannot be placed under the reserved path {1}.",
   "es": "podConfig.volumes[{0}].mountPath no puede ubicarse bajo la ruta reservada {1}.",
   "ja": "podConfig.volumes[{0}].mountPath は予約パス {1} の配下に置けません。",
   "ko": "podConfig.volumes[{0}].mountPath 는 예약 경로 {1} 아래에 둘 수 없습니다.",
   "re": "^podConfig\\.volumes\\[(.+?)\\]\\.mountPath\\ 는\\ 예약\\ 경로\\ (.+?)\\ 아래에\\ 둘\\ 수\\ 없습니다\\.$",
   "zh": "podConfig.volumes[{0}].mountPath 不能位于保留路径 {1} 之下。"
  },
  {
   "en": "ports.protocol must be one of {0}.",
   "es": "ports.protocol debe ser uno de {0}.",
   "ja": "ports.protocol は {0} のいずれかである必要があります。",
   "ko": "ports.protocol 은 {0} 중 하나여야 합니다.",
   "re": "^ports\\.protocol\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "ports.protocol 必须是 {0} 之一。"
  },
  {
   "en": "preset must be one of {0}.",
   "es": "preset debe ser uno de {0}.",
   "ja": "preset は {0} のいずれかである必要があります。",
   "ko": "preset 은 {0} 중 하나여야 합니다.",
   "re": "^preset\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "preset 必须是 {0} 之一。"
  },
  {
   "en": "pricing.{0} must be a number of 0 or greater.",
   "es": "pricing.{0} debe ser un número igual o mayor que 0.",
   "ja": "pricing.{0} は 0 以上の数値である必要があります。",
   "ko": "pricing.{0} 는 0 이상의 숫자.",
   "re": "^pricing\\.(.+?)\\ 는\\ 0\\ 이상의\\ 숫자\\.$",
   "zh": "pricing.{0} 必须是大于或等于 0 的数字。"
  },
  {
   "en": "priority must be one of {0}.",
   "es": "priority debe ser uno de {0}.",
   "ja": "priority は {0} のいずれかである必要があります。",
   "ko": "priority 는 {0} 중 하나여야 합니다.",
   "re": "^priority\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "priority 必须是 {0} 之一。"
  },
  {
   "en": "profileImage must not exceed {0} bytes.",
   "es": "profileImage no puede superar los {0} bytes.",
   "ja": "profileImage は {0} バイトを超えることはできません。",
   "ko": "profileImage 는 {0} 바이트를 넘을 수 없습니다.",
   "re": "^profileImage\\ 는\\ (.+?)\\ 바이트를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "profileImage 不能超过 {0} 字节。"
  },
  {
   "en": "program.image must start with {0}.",
   "es": "program.image debe comenzar con {0}.",
   "ja": "program.image は {0} で始まる必要があります。",
   "ko": "program.image 는 {0} 로 시작해야 합니다.",
   "re": "^program\\.image\\ 는\\ (.+?)\\ 로\\ 시작해야\\ 합니다\\.$",
   "zh": "program.image 必须以 {0} 开头。"
  },
  {
   "en": "projectId must be {0} characters or fewer.",
   "es": "projectId debe tener {0} caracteres o menos.",
   "ja": "projectId は {0} 文字以下にしてください。",
   "ko": "projectId 는 {0}자 이하여야 합니다.",
   "re": "^projectId\\ 는\\ (.+?)자\\ 이하여야\\ 합니다\\.$",
   "zh": "projectId 不得超过 {0} 个字符。"
  },
  {
   "en": "prompt must not exceed {0} bytes in UTF-8.",
   "es": "prompt no puede superar los {0} bytes en UTF-8.",
   "ja": "prompt は UTF-8 換算で {0} バイトを超えることはできません。",
   "ko": "prompt 는 UTF-8 기준 {0}바이트를 넘을 수 없습니다.",
   "re": "^prompt\\ 는\\ UTF\\-8\\ 기준\\ (.+?)바이트를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "prompt 按 UTF-8 计算不能超过 {0} 字节。"
  },
  {
   "en": "Provider '{0}' does not support tool calls.",
   "es": "El proveedor '{0}' no admite llamadas a herramientas.",
   "ja": "プロバイダー '{0}' はツール呼び出しをサポートしていません。",
   "ko": "provider '{0}' 는 도구 호출을 지원하지 않습니다.",
   "re": "^provider\\ '(.+?)'\\ 는\\ 도구\\ 호출을\\ 지원하지\\ 않습니다\\.$",
   "zh": "提供商 '{0}' 不支持工具调用。"
  },
  {
   "en": "providerId must be one of {0}.",
   "es": "providerId debe ser uno de {0}.",
   "ja": "providerId は {0} のいずれかである必要があります。",
   "ko": "providerId 는 {0} 중 하나여야 합니다.",
   "re": "^providerId\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "providerId 必须是 {0} 之一。"
  },
  {
   "en": "purpose must be at most {0} characters",
   "es": "purpose debe tener como máximo {0} caracteres",
   "ja": "purpose は {0} 文字以下",
   "ko": "purpose 는 {0}자 이하",
   "re": "^purpose\\ 는\\ (.+?)자\\ 이하$",
   "zh": "purpose 不得超过 {0} 个字符"
  },
  {
   "en": "query must not exceed {0} characters.",
   "es": "query no puede superar los {0} caracteres.",
   "ja": "query は {0} 文字を超えることはできません。",
   "ko": "query 는 {0}자를 넘을 수 없습니다.",
   "re": "^query\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "query 不能超过 {0} 个字符。"
  },
  {
   "en": "Rate limit exceeded: the limit of {0} requests per minute has been reached.",
   "es": "Límite de velocidad excedido: se alcanzó el límite de {0} solicitudes por minuto.",
   "ja": "レート制限を超過しました: 1 分あたりのリクエスト数の上限 {0} 件に達しました。",
   "ko": "rate limit 초과: 분당 요청 {0}건 제한에 도달했습니다.",
   "re": "^rate\\ limit\\ 초과:\\ 분당\\ 요청\\ (.+?)건\\ 제한에\\ 도달했습니다\\.$",
   "zh": "超出速率限制:已达到每分钟 {0} 次请求的上限。"
  },
  {
   "en": "Rate limit exceeded: the limit of {0} tokens per minute has been reached.",
   "es": "Límite de velocidad excedido: se alcanzó el límite de {0} tokens por minuto.",
   "ja": "レート制限を超過しました: 1 分あたりのトークン数の上限 {0} に達しました。",
   "ko": "rate limit 초과: 분당 토큰 {0} 제한에 도달했습니다.",
   "re": "^rate\\ limit\\ 초과:\\ 분당\\ 토큰\\ (.+?)\\ 제한에\\ 도달했습니다\\.$",
   "zh": "超出速率限制:已达到每分钟 {0} 个 token 的上限。"
  },
  {
   "en": "rateLimit.windowSeconds must be between 1 and {0} seconds.",
   "es": "rateLimit.windowSeconds debe estar entre 1 y {0} segundos.",
   "ja": "rateLimit.windowSeconds は 1~{0} 秒です。",
   "ko": "rateLimit.windowSeconds 는 1~{0} 초입니다.",
   "re": "^rateLimit\\.windowSeconds\\ 는\\ 1\\~(.+?)\\ 초입니다\\.$",
   "zh": "rateLimit.windowSeconds 为 1~{0} 秒。"
  },
  {
   "en": "rating must be one of {0}.",
   "es": "rating debe ser uno de {0}.",
   "ja": "rating は {0} のいずれかである必要があります。",
   "ko": "rating 은 {0} 중 하나여야 합니다.",
   "re": "^rating\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "rating 必须是 {0} 之一。"
  },
  {
   "en": "Failed to update realm ({0}): {1}",
   "es": "Error al actualizar el realm ({0}): {1}",
   "ja": "realm の更新に失敗しました({0}): {1}",
   "ko": "realm 갱신 실패({0}): {1}",
   "re": "^realm\\ 갱신\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "更新 realm 失败({0}):{1}"
  },
  {
   "en": "Failed to delete realm ({0}): {1}",
   "es": "Error al eliminar el realm ({0}): {1}",
   "ja": "realm の削除に失敗しました({0}): {1}",
   "ko": "realm 삭제 실패({0}): {1}",
   "re": "^realm\\ 삭제\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "删除 realm 失败({0}):{1}"
  },
  {
   "en": "Failed to create realm ({0}): {1}",
   "es": "Error al crear el realm ({0}): {1}",
   "ja": "realm の作成に失敗しました({0}): {1}",
   "ko": "realm 생성 실패({0}): {1}",
   "re": "^realm\\ 생성\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "创建 realm 失败({0}):{1}"
  },
  {
   "en": "Failed to retrieve realm ({0}): {1}",
   "es": "Error al consultar el realm ({0}): {1}",
   "ja": "realm の取得に失敗しました({0}): {1}",
   "ko": "realm 조회 실패({0}): {1}",
   "re": "^realm\\ 조회\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "查询 realm 失败({0}):{1}"
  },
  {
   "en": "Failed to retrieve the realm-management client ({0})",
   "es": "Error al consultar el cliente realm-management ({0})",
   "ja": "realm-management クライアントの取得に失敗しました({0})",
   "ko": "realm-management 클라이언트 조회 실패({0})",
   "re": "^realm\\-management\\ 클라이언트\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询 realm-management 客户端失败({0})"
  },
  {
   "en": "requestId must be a string of {0} characters or fewer.",
   "es": "requestId debe ser una cadena de {0} caracteres o menos.",
   "ja": "requestId は {0} 文字以下の文字列である必要があります。",
   "ko": "requestId 는 {0}자 이하 문자열이어야 합니다.",
   "re": "^requestId\\ 는\\ (.+?)자\\ 이하\\ 문자열이어야\\ 합니다\\.$",
   "zh": "requestId 必须是不超过 {0} 个字符的字符串。"
  },
  {
   "en": "Resource type '{0}' is duplicated in requiredResources.",
   "es": "El tipo de recurso '{0}' está duplicado en requiredResources.",
   "ja": "requiredResources でリソースタイプ '{0}' が重複しています。",
   "ko": "requiredResources 에 리소스 타입 '{0}' 이(가) 중복됩니다.",
   "re": "^requiredResources\\ 에\\ 리소스\\ 타입\\ '(.+?)'\\ 이\\(가\\)\\ 중복됩니다\\.$",
   "zh": "requiredResources 中的资源类型 '{0}' 重复。"
  },
  {
   "en": "resource is one of {0}.",
   "es": "resource es uno de {0}.",
   "ja": "resource は {0} のいずれかです。",
   "ko": "resource 는 {0} 중 하나입니다.",
   "re": "^resource\\ 는\\ (.+?)\\ 중\\ 하나입니다\\.$",
   "zh": "resource 为 {0} 之一。"
  },
  {
   "en": "resourceMode must be one of {0}.",
   "es": "resourceMode debe ser uno de {0}.",
   "ja": "resourceMode は {0} のいずれかである必要があります。",
   "ko": "resourceMode 는 {0} 중 하나여야 합니다.",
   "re": "^resourceMode\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "resourceMode 必须是 {0} 之一。"
  },
  {
   "en": "result must be chosen from {0}: {1}",
   "es": "result debe elegirse entre {0}: {1}",
   "ja": "result は {0} から選択してください: {1}",
   "ko": "result 는 {0} 중에서 고릅니다: {1}",
   "re": "^result\\ 는\\ (.+?)\\ 중에서\\ 고릅니다:\\ (.+?)$",
   "zh": "result 须从 {0} 中选择:{1}"
  },
  {
   "en": "No manifest to roll back to remains for revision {0}.",
   "es": "No queda ningún manifiesto al que revertir para la revisión {0}.",
   "ja": "revision {0} には元に戻せるマニフェストが残っていません。",
   "ko": "revision {0} 에 되돌릴 매니페스트가 남아 있지 않습니다.",
   "re": "^revision\\ (.+?)\\ 에\\ 되돌릴\\ 매니페스트가\\ 남아\\ 있지\\ 않습니다\\.$",
   "zh": "revision {0} 已没有可回滚的清单。"
  },
  {
   "en": "roleIds must not exceed {0} items.",
   "es": "roleIds no puede superar los {0} elementos.",
   "ja": "roleIds は {0} 件を超えることはできません。",
   "ko": "roleIds 는 최대 {0}개까지 줄 수 있습니다.",
   "re": "^roleIds\\ 는\\ 최대\\ (.+?)개까지\\ 줄\\ 수\\ 있습니다\\.$",
   "zh": "roleIds 不能超过 {0} 项。"
  },
  {
   "en": "Each item in roleIds must not exceed {0} characters.",
   "es": "Cada elemento de roleIds no puede superar los {0} caracteres.",
   "ja": "roleIds の各項目は {0} 文字を超えることはできません。",
   "ko": "roleIds 의 항목은 {0}자를 넘을 수 없습니다.",
   "re": "^roleIds\\ 의\\ 항목은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "roleIds 的每一项都不能超过 {0} 个字符。"
  },
  {
   "en": "Each item in roleIds must not exceed {0} characters.",
   "es": "Cada elemento de roleIds no puede superar los {0} caracteres.",
   "ja": "roleIds の各項目は {0} 文字を超えることはできません。",
   "ko": "roleIds 항목은 {0}자를 넘을 수 없습니다.",
   "re": "^roleIds\\ 항목은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "roleIds 的每一项都不能超过 {0} 个字符。"
  },
  {
   "en": "routing.mode is one of {0}.",
   "es": "routing.mode es uno de {0}.",
   "ja": "routing.mode は {0} のいずれかです。",
   "ko": "routing.mode 는 {0} 중 하나.",
   "re": "^routing\\.mode\\ 는\\ (.+?)\\ 중\\ 하나\\.$",
   "zh": "routing.mode 为 {0} 之一。"
  },
  {
   "en": "rules.bannedWords.words must be an array of at most {0} items.",
   "es": "rules.bannedWords.words debe ser un arreglo de como máximo {0} elementos.",
   "ja": "rules.bannedWords.words は最大 {0} 件の配列である必要があります。",
   "ko": "rules.bannedWords.words 는 최대 {0}개의 배열이어야 합니다.",
   "re": "^rules\\.bannedWords\\.words\\ 는\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "rules.bannedWords.words 必须是最多包含 {0} 项的数组。"
  },
  {
   "en": "rules.pii.categories must be chosen from {0}.",
   "es": "rules.pii.categories debe elegirse entre {0}.",
   "ja": "rules.pii.categories は {0} から選択する必要があります。",
   "ko": "rules.pii.categories 는 {0} 중에서 골라야 합니다.",
   "re": "^rules\\.pii\\.categories\\ 는\\ (.+?)\\ 중에서\\ 골라야\\ 합니다\\.$",
   "zh": "rules.pii.categories 必须从 {0} 中选择。"
  },
  {
   "en": "rules.toolApproval.tools must be an array of at most {0} items.",
   "es": "rules.toolApproval.tools debe ser un arreglo de como máximo {0} elementos.",
   "ja": "rules.toolApproval.tools は最大 {0} 件の配列である必要があります。",
   "ko": "rules.toolApproval.tools 는 최대 {0}개의 배열이어야 합니다.",
   "re": "^rules\\.toolApproval\\.tools\\ 는\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "rules.toolApproval.tools 必须是最多包含 {0} 项的数组。"
  },
  {
   "en": "rules.topics.allowed must be a string of {0} characters or fewer.",
   "es": "rules.topics.allowed debe ser una cadena de {0} caracteres o menos.",
   "ja": "rules.topics.allowed は {0} 文字以下の文字列である必要があります。",
   "ko": "rules.topics.allowed 는 {0}자 이하 문자열이어야 합니다.",
   "re": "^rules\\.topics\\.allowed\\ 는\\ (.+?)자\\ 이하\\ 문자열이어야\\ 합니다\\.$",
   "zh": "rules.topics.allowed 必须是不超过 {0} 个字符的字符串。"
  },
  {
   "en": "rules.topics.refusalMessage must be a string of {0} characters or fewer.",
   "es": "rules.topics.refusalMessage debe ser una cadena de {0} caracteres o menos.",
   "ja": "rules.topics.refusalMessage は {0} 文字以下の文字列である必要があります。",
   "ko": "rules.topics.refusalMessage 는 {0}자 이하 문자열이어야 합니다.",
   "re": "^rules\\.topics\\.refusalMessage\\ 는\\ (.+?)자\\ 이하\\ 문자열이어야\\ 합니다\\.$",
   "zh": "rules.topics.refusalMessage 必须是不超过 {0} 个字符的字符串。"
  },
  {
   "en": "rules.{0} must be an object.",
   "es": "rules.{0} debe ser un objeto.",
   "ja": "rules.{0} はオブジェクトである必要があります。",
   "ko": "rules.{0} 은(는) 객체여야 합니다.",
   "re": "^rules\\.(.+?)\\ 은\\(는\\)\\ 객체여야\\ 합니다\\.$",
   "zh": "rules.{0} 必须是对象。"
  },
  {
   "en": "rules.{0} is required.",
   "es": "rules.{0} es obligatorio.",
   "ja": "rules.{0} は必須です。",
   "ko": "rules.{0} 이(가) 필요합니다.",
   "re": "^rules\\.(.+?)\\ 이\\(가\\)\\ 필요합니다\\.$",
   "zh": "rules.{0} 为必填项。"
  },
  {
   "en": "Run '{0}' was not found.",
   "es": "No se encontró la ejecución '{0}'.",
   "ja": "run '{0}' が見つかりません。",
   "ko": "run '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^run\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到 run '{0}'。"
  },
  {
   "en": "runConfig.units.items must be an array of 1 to {0} items.",
   "es": "runConfig.units.items debe ser un arreglo de 1 a {0} elementos.",
   "ja": "runConfig.units.items は 1~{0} 件の配列である必要があります。",
   "ko": "runConfig.units.items 는 1 ~ {0}개 배열이어야 합니다.",
   "re": "^runConfig\\.units\\.items\\ 는\\ 1\\ \\~\\ (.+?)개\\ 배열이어야\\ 합니다\\.$",
   "zh": "runConfig.units.items 必须是包含 1~{0} 项的数组。"
  },
  {
   "en": "runConfig.{0} must be 100 characters or fewer.",
   "es": "runConfig.{0} debe tener 100 caracteres o menos.",
   "ja": "runConfig.{0} は 100 文字以下です。",
   "ko": "runConfig.{0} 는 100자 이하입니다.",
   "re": "^runConfig\\.(.+?)\\ 는\\ 100자\\ 이하입니다\\.$",
   "zh": "runConfig.{0} 不得超过 100 个字符。"
  },
  {
   "en": "runConfig.{0} must be between {1} and {2}.",
   "es": "runConfig.{0} debe estar entre {1} y {2}.",
   "ja": "runConfig.{0} は {1} から {2} の範囲である必要があります。",
   "ko": "runConfig.{0} 는 {1} ~ {2} 사이여야 합니다.",
   "re": "^runConfig\\.(.+?)\\ 는\\ (.+?)\\ \\~\\ (.+?)\\ 사이여야\\ 합니다\\.$",
   "zh": "runConfig.{0} 必须在 {1} 到 {2} 之间。"
  },
  {
   "en": "runConfig.{0} must be a number.",
   "es": "runConfig.{0} debe ser un número.",
   "ja": "runConfig.{0} は数値である必要があります。",
   "ko": "runConfig.{0} 는 숫자여야 합니다.",
   "re": "^runConfig\\.(.+?)\\ 는\\ 숫자여야\\ 합니다\\.$",
   "zh": "runConfig.{0} 必须是数字。"
  },
  {
   "en": "runtimeProjectId must not exceed {0} characters.",
   "es": "runtimeProjectId no puede superar los {0} caracteres.",
   "ja": "runtimeProjectId は {0} 文字を超えることはできません。",
   "ko": "runtimeProjectId 는 {0}자를 넘을 수 없습니다.",
   "re": "^runtimeProjectId\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "runtimeProjectId 不能超过 {0} 个字符。"
  },
  {
   "en": "sampler must be one of {0}.",
   "es": "sampler debe ser uno de {0}.",
   "ja": "sampler は {0} のいずれかである必要があります。",
   "ko": "sampler 는 {0} 중 하나여야 합니다.",
   "re": "^sampler\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "sampler 必须是 {0} 之一。"
  },
  {
   "en": "scheduleMinutes must be between 0 and {0}.",
   "es": "scheduleMinutes debe estar entre 0 y {0}.",
   "ja": "scheduleMinutes は 0 から {0} の範囲である必要があります。",
   "ko": "scheduleMinutes 는 0~{0} 사이여야 합니다.",
   "re": "^scheduleMinutes\\ 는\\ 0\\~(.+?)\\ 사이여야\\ 합니다\\.$",
   "zh": "scheduleMinutes 必须在 0 到 {0} 之间。"
  },
  {
   "en": "scope must be one of {0}.",
   "es": "scope debe ser uno de {0}.",
   "ja": "scope は {0} のいずれかである必要があります。",
   "ko": "scope 값은 {0} 중 하나여야 합니다.",
   "re": "^scope\\ 값은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "scope 必须是 {0} 之一。"
  },
  {
   "en": "searchSpace '{0}' uses a log scale, so low must be greater than 0.",
   "es": "searchSpace '{0}' usa escala log, por lo que low debe ser mayor que 0.",
   "ja": "searchSpace '{0}' は log スケールのため、low は 0 より大きい必要があります。",
   "ko": "searchSpace '{0}' 는 log 스케일이라 low 가 0보다 커야 합니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 는\\ log\\ 스케일이라\\ low\\ 가\\ 0보다\\ 커야\\ 합니다\\.$",
   "zh": "searchSpace '{0}' 使用 log 刻度,因此 low 必须大于 0。"
  },
  {
   "en": "searchSpace '{0}' must satisfy low < high.",
   "es": "searchSpace '{0}' debe cumplir low < high.",
   "ja": "searchSpace '{0}' は low < high である必要があります。",
   "ko": "searchSpace '{0}' 는 low < high 여야 합니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 는\\ low\\ <\\ high\\ 여야\\ 합니다\\.$",
   "zh": "searchSpace '{0}' 必须满足 low < high。"
  },
  {
   "en": "choices of searchSpace '{0}' contain duplicates.",
   "es": "choices de searchSpace '{0}' contiene duplicados.",
   "ja": "searchSpace '{0}' の choices が重複しています。",
   "ko": "searchSpace '{0}' 의 choices 가 중복됩니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 의\\ choices\\ 가\\ 중복됩니다\\.$",
   "zh": "searchSpace '{0}' 的 choices 有重复项。"
  },
  {
   "en": "choices of searchSpace '{0}' must have 2 to {1} items.",
   "es": "choices de searchSpace '{0}' debe tener de 2 a {1} elementos.",
   "ja": "searchSpace '{0}' の choices は 2~{1} 件である必要があります。",
   "ko": "searchSpace '{0}' 의 choices 는 2~{1}개여야 합니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 의\\ choices\\ 는\\ 2\\~(.+?)개여야\\ 합니다\\.$",
   "zh": "searchSpace '{0}' 的 choices 必须为 2~{1} 项。"
  },
  {
   "en": "choices of searchSpace '{0}' must be strings or numbers.",
   "es": "choices de searchSpace '{0}' debe contener cadenas de texto o números.",
   "ja": "searchSpace '{0}' の choices は文字列または数値である必要があります。",
   "ko": "searchSpace '{0}' 의 choices 는 문자열/숫자여야 합니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 의\\ choices\\ 는\\ 문자열/숫자여야\\ 합니다\\.$",
   "zh": "searchSpace '{0}' 的 choices 必须是字符串或数字。"
  },
  {
   "en": "log of searchSpace '{0}' must be true or false.",
   "es": "log de searchSpace '{0}' debe ser true o false.",
   "ja": "searchSpace '{0}' の log は true または false である必要があります。",
   "ko": "searchSpace '{0}' 의 log 는 true/false 여야 합니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 의\\ log\\ 는\\ true/false\\ 여야\\ 합니다\\.$",
   "zh": "searchSpace '{0}' 的 log 必须是 true 或 false。"
  },
  {
   "en": "low/high of searchSpace '{0}' must be integers.",
   "es": "low/high de searchSpace '{0}' deben ser enteros.",
   "ja": "searchSpace '{0}' の low/high は整数である必要があります。",
   "ko": "searchSpace '{0}' 의 low/high 는 정수여야 합니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 의\\ low/high\\ 는\\ 정수여야\\ 합니다\\.$",
   "zh": "searchSpace '{0}' 的 low/high 必须是整数。"
  },
  {
   "en": "step of searchSpace '{0}' must be positive and cannot be used together with log.",
   "es": "step de searchSpace '{0}' debe ser positivo y no puede usarse junto con log.",
   "ja": "searchSpace '{0}' の step は正の数で、log と併用できません。",
   "ko": "searchSpace '{0}' 의 step 은 양수이고 log 와 함께 쓸 수 없습니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 의\\ step\\ 은\\ 양수이고\\ log\\ 와\\ 함께\\ 쓸\\ 수\\ 없습니다\\.$",
   "zh": "searchSpace '{0}' 的 step 必须为正数,且不能与 log 同时使用。"
  },
  {
   "en": "type of searchSpace '{0}' must be one of {1}.",
   "es": "type de searchSpace '{0}' debe ser uno de {1}.",
   "ja": "searchSpace '{0}' の type は {1} のいずれかである必要があります。",
   "ko": "searchSpace '{0}' 의 type 은 {1} 중 하나여야 합니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 의\\ type\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "searchSpace '{0}' 的 type 必须是 {1} 之一。"
  },
  {
   "en": "{1} of searchSpace '{0}' must be a number.",
   "es": "{1} de searchSpace '{0}' debe ser un número.",
   "ja": "searchSpace '{0}' の {1} は数値である必要があります。",
   "ko": "searchSpace '{0}' 의 {1} 은(는) 숫자여야 합니다.",
   "re": "^searchSpace\\ '(.+?)'\\ 의\\ (.+?)\\ 은\\(는\\)\\ 숫자여야\\ 합니다\\.$",
   "zh": "searchSpace '{0}' 的 {1} 必须是数字。"
  },
  {
   "en": "Duplicate searchSpace key '{0}'.",
   "es": "La clave '{0}' de searchSpace está duplicada.",
   "ja": "searchSpace のキー '{0}' が重複しています。",
   "ko": "searchSpace key '{0}' 가 중복됩니다.",
   "re": "^searchSpace\\ key\\ '(.+?)'\\ 가\\ 중복됩니다\\.$",
   "zh": "searchSpace 的键 '{0}' 重复。"
  },
  {
   "en": "searchSpace must not exceed {0} items.",
   "es": "searchSpace no puede superar los {0} elementos.",
   "ja": "searchSpace は {0} 件を超えることはできません。",
   "ko": "searchSpace 는 {0}개를 넘을 수 없습니다.",
   "re": "^searchSpace\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "searchSpace 不能超过 {0} 项。"
  },
  {
   "en": "section must be {0}.",
   "es": "section debe ser {0}.",
   "ja": "section は {0} である必要があります。",
   "ko": "section 값은 {0} 여야 합니다.",
   "re": "^section\\ 값은\\ (.+?)\\ 여야\\ 합니다\\.$",
   "zh": "section 必须为 {0}。"
  },
  {
   "en": "The section field must be {0}.",
   "es": "El campo section debe ser {0}.",
   "ja": "section フィールド は {0} である必要があります。",
   "ko": "section 필드는 {0} 여야 합니다.",
   "re": "^section\\ 필드는\\ (.+?)\\ 여야\\ 합니다\\.$",
   "zh": "section 字段 必须为 {0}。"
  },
  {
   "en": "serviceProtocol must be one of {0}.",
   "es": "serviceProtocol debe ser uno de {0}.",
   "ja": "serviceProtocol は {0} のいずれかである必要があります。",
   "ko": "serviceProtocol 은 {0} 중 하나여야 합니다.",
   "re": "^serviceProtocol\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "serviceProtocol 必须是 {0} 之一。"
  },
  {
   "en": "servingIds must not exceed {0} items.",
   "es": "servingIds no puede superar los {0} elementos.",
   "ja": "servingIds は {0} 件を超えることはできません。",
   "ko": "servingIds 는 {0}개를 넘을 수 없습니다.",
   "re": "^servingIds\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "servingIds 不能超过 {0} 项。"
  },
  {
   "en": "Each item in servingIds must not exceed {0} characters.",
   "es": "Cada elemento de servingIds no puede superar los {0} caracteres.",
   "ja": "servingIds の各項目は {0} 文字を超えることはできません。",
   "ko": "servingIds 의 각 항목은 {0}자를 넘을 수 없습니다.",
   "re": "^servingIds\\ 의\\ 각\\ 항목은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "servingIds 的每一项都不能超过 {0} 个字符。"
  },
  {
   "en": "shareType must be one of {0}.",
   "es": "shareType debe ser uno de {0}.",
   "ja": "shareType は {0} のいずれかである必要があります。",
   "ko": "shareType 은 {0} 중 하나여야 합니다.",
   "re": "^shareType\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "shareType 必须是 {0} 之一。"
  },
  {
   "en": "sort must be one of {0}.",
   "es": "sort debe ser uno de {0}.",
   "ja": "sort は {0} のいずれかである必要があります。",
   "ko": "sort 값은 {0} 중 하나여야 합니다.",
   "re": "^sort\\ 값은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "sort 必须是 {0} 之一。"
  },
  {
   "en": "source must be 2 to 63 characters of lowercase letters, digits and hyphens ({0} cannot be used).",
   "es": "source debe tener de 2 a 63 caracteres entre minúsculas, números y guiones ({0} no se puede usar).",
   "ja": "source は英小文字・数字・ハイフンの 2~63 文字である必要があります({0} は使用できません)。",
   "ko": "source 는 영문 소문자 · 숫자 · 하이픈 2 ~ 63자여야 합니다({0} 는 쓸 수 없습니다).",
   "re": "^source\\ 는\\ 영문\\ 소문자\\ ·\\ 숫자\\ ·\\ 하이픈\\ 2\\ \\~\\ 63자여야\\ 합니다\\((.+?)\\ 는\\ 쓸\\ 수\\ 없습니다\\)\\.$",
   "zh": "source 必须是由小写字母、数字和连字符组成的 2~63 个字符({0} 不可使用)。"
  },
  {
   "en": "sourceFormat must be one of {0}.",
   "es": "sourceFormat debe ser uno de {0}.",
   "ja": "sourceFormat は {0} のいずれかである必要があります。",
   "ko": "sourceFormat 은 {0} 중 하나여야 합니다.",
   "re": "^sourceFormat\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "sourceFormat 必须是 {0} 之一。"
  },
  {
   "en": "sourceGitUrl must not exceed {0} characters.",
   "es": "sourceGitUrl no puede superar los {0} caracteres.",
   "ja": "sourceGitUrl は {0} 文字を超えることはできません。",
   "ko": "sourceGitUrl 은 {0}자를 넘을 수 없습니다.",
   "re": "^sourceGitUrl\\ 은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "sourceGitUrl 不能超过 {0} 个字符。"
  },
  {
   "en": "A deployment for sourceRef '{0}' already exists.",
   "es": "Ya existe un despliegue para sourceRef '{0}'.",
   "ja": "sourceRef '{0}' のデプロイがすでに存在します。",
   "ko": "sourceRef '{0}' 의 배포가 이미 있습니다.",
   "re": "^sourceRef\\ '(.+?)'\\ 의\\ 배포가\\ 이미\\ 있습니다\\.$",
   "zh": "sourceRef '{0}' 的部署已存在。"
  },
  {
   "en": "type in spec.columns must be one of {0}: {1}",
   "es": "type en spec.columns debe ser uno de {0}: {1}",
   "ja": "spec.columns の type は {0} のいずれかである必要があります: {1}",
   "ko": "spec.columns 의 type 은 {0} 중 하나여야 합니다: {1}",
   "re": "^spec\\.columns\\ 의\\ type\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다:\\ (.+?)$",
   "zh": "spec.columns 的 type 必须是 {0} 之一:{1}"
  },
  {
   "en": "min is greater than max in spec.columns[{0}].",
   "es": "En spec.columns[{0}], min es mayor que max.",
   "ja": "spec.columns[{0}] の min が max より大きいです。",
   "ko": "spec.columns[{0}] 의 min 이 max 보다 큽니다.",
   "re": "^spec\\.columns\\[(.+?)\\]\\ 의\\ min\\ 이\\ max\\ 보다\\ 큽니다\\.$",
   "zh": "spec.columns[{0}] 的 min 大于 max。"
  },
  {
   "en": "min/max in spec.columns[{0}] can only be used when type is number or integer.",
   "es": "min/max en spec.columns[{0}] solo puede usarse cuando type es number o integer.",
   "ja": "spec.columns[{0}] の min/max は type が number・integer の場合のみ使用できます。",
   "ko": "spec.columns[{0}] 의 min/max 는 type 이 number·integer 일 때만 쓸 수 있습니다.",
   "re": "^spec\\.columns\\[(.+?)\\]\\ 의\\ min/max\\ 는\\ type\\ 이\\ number·integer\\ 일\\ 때만\\ 쓸\\ 수\\ 있습니다\\.$",
   "zh": "spec.columns[{0}] 的 min/max 仅在 type 为 number·integer 时可用。"
  },
  {
   "en": "spec.columns[{0}].allowed must be a list of values.",
   "es": "spec.columns[{0}].allowed debe ser una lista de valores.",
   "ja": "spec.columns[{0}].allowed は値のリストである必要があります。",
   "ko": "spec.columns[{0}].allowed 는 값 목록이어야 합니다.",
   "re": "^spec\\.columns\\[(.+?)\\]\\.allowed\\ 는\\ 값\\ 목록이어야\\ 합니다\\.$",
   "zh": "spec.columns[{0}].allowed 必须是值列表。"
  },
  {
   "en": "spec.columns[{0}].{1} must be a number.",
   "es": "spec.columns[{0}].{1} debe ser un número.",
   "ja": "spec.columns[{0}].{1} は数値である必要があります。",
   "ko": "spec.columns[{0}].{1} 는 숫자여야 합니다.",
   "re": "^spec\\.columns\\[(.+?)\\]\\.(.+?)\\ 는\\ 숫자여야\\ 합니다\\.$",
   "zh": "spec.columns[{0}].{1} 必须是数字。"
  },
  {
   "en": "sso-service call failed: {0}",
   "es": "Error al llamar a sso-service: {0}",
   "ja": "sso-service の呼び出しに失敗しました: {0}",
   "ko": "sso-service 호출 실패: {0}",
   "re": "^sso\\-service\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "调用 sso-service 失败:{0}"
  },
  {
   "en": "The stable weight must be at least {0} (currently {1}).",
   "es": "El peso de stable debe ser como mínimo {0} (actualmente {1}).",
   "ja": "stable の重みは {0} 以上である必要があります(現在 {1})。",
   "ko": "stable 가중치는 {0} 이상이어야 합니다(현재 {1}).",
   "re": "^stable\\ 가중치는\\ (.+?)\\ 이상이어야\\ 합니다\\(현재\\ (.+?)\\)\\.$",
   "zh": "stable 权重必须大于或等于 {0}(当前为 {1})。"
  },
  {
   "en": "status must be one of {0}.",
   "es": "status debe ser uno de {0}.",
   "ja": "status は {0} のいずれかである必要があります。",
   "ko": "status 값은 {0} 중 하나여야 합니다.",
   "re": "^status\\ 값은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "status 必须是 {0} 之一。"
  },
  {
   "en": "status must be {0}.",
   "es": "status debe ser {0}.",
   "ja": "status は {0} である必要があります。",
   "ko": "status 는 {0} 여야 합니다.",
   "re": "^status\\ 는\\ (.+?)\\ 여야\\ 합니다\\.$",
   "zh": "status 必须为 {0}。"
  },
  {
   "en": "status must be one of {0}.",
   "es": "status debe ser uno de {0}.",
   "ja": "status は {0} のいずれかである必要があります。",
   "ko": "status 는 {0} 중 하나여야 합니다.",
   "re": "^status\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "status 必须是 {0} 之一。"
  },
  {
   "en": "status is one of {0}.",
   "es": "status es uno de {0}.",
   "ja": "status は {0} のいずれかです。",
   "ko": "status 는 {0} 중 하나입니다.",
   "re": "^status\\ 는\\ (.+?)\\ 중\\ 하나입니다\\.$",
   "zh": "status 为 {0} 之一。"
  },
  {
   "en": "steps[].extraApproverIds must be an array of at most {0} items.",
   "es": "steps[].extraApproverIds debe ser un arreglo de como máximo {0} elementos.",
   "ja": "steps[].extraApproverIds は最大 {0} 件の配列である必要があります。",
   "ko": "steps[].extraApproverIds 필드는 최대 {0}개의 배열이어야 합니다.",
   "re": "^steps\\[\\]\\.extraApproverIds\\ 필드는\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "steps[].extraApproverIds 必须是最多包含 {0} 项的数组。"
  },
  {
   "en": "Items in steps[].extraApproverIds must be strings of 1 to {0} characters.",
   "es": "Los elementos de steps[].extraApproverIds deben ser cadenas de texto de 1 a {0} caracteres.",
   "ja": "steps[].extraApproverIds の項目は 1~{0} 文字の文字列である必要があります。",
   "ko": "steps[].extraApproverIds 항목은 1~{0}자 문자열이어야 합니다.",
   "re": "^steps\\[\\]\\.extraApproverIds\\ 항목은\\ 1\\~(.+?)자\\ 문자열이어야\\ 합니다\\.$",
   "zh": "steps[].extraApproverIds 的项必须是 1~{0} 个字符的字符串。"
  },
  {
   "en": "Each item in steps[].notifyChannels must be one of {0}.",
   "es": "Cada elemento de steps[].notifyChannels debe ser uno de {0}.",
   "ja": "steps[].notifyChannels の各項目は {0} のいずれかである必要があります。",
   "ko": "steps[].notifyChannels 항목은 {0} 중 하나여야 합니다.",
   "re": "^steps\\[\\]\\.notifyChannels\\ 항목은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "steps[].notifyChannels 的每一项都必须是 {0} 之一。"
  },
  {
   "en": "strategy must be one of {0}.",
   "es": "strategy debe ser uno de {0}.",
   "ja": "strategy は {0} のいずれかである必要があります。",
   "ko": "strategy 는 {0} 중 하나여야 합니다.",
   "re": "^strategy\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "strategy 必须是 {0} 之一。"
  },
  {
   "en": "studioSettings.serviceReplicas must be between 0 and {0}.",
   "es": "studioSettings.serviceReplicas debe estar entre 0 y {0}.",
   "ja": "studioSettings.serviceReplicas は 0 以上 {0} 以下である必要があります。",
   "ko": "studioSettings.serviceReplicas 값은 0 이상 {0} 이하여야 합니다.",
   "re": "^studioSettings\\.serviceReplicas\\ 값은\\ 0\\ 이상\\ (.+?)\\ 이하여야\\ 합니다\\.$",
   "zh": "studioSettings.serviceReplicas 必须在 0 到 {0} 之间。"
  },
  {
   "en": "The studioSettings.{0} field is required.",
   "es": "El campo studioSettings.{0} es obligatorio.",
   "ja": "studioSettings.{0} フィールドは必須です。",
   "ko": "studioSettings.{0} 필드는 필수입니다.",
   "re": "^studioSettings\\.(.+?)\\ 필드는\\ 필수입니다\\.$",
   "zh": "studioSettings.{0} 字段为必填项。"
  },
  {
   "en": "The tags field must be an array of at most {0} items.",
   "es": "El campo tags debe ser un arreglo de como máximo {0} elementos.",
   "ja": "tags フィールド は最大 {0} 件の配列である必要があります。",
   "ko": "tags 필드는 최대 {0}개의 배열이어야 합니다.",
   "re": "^tags\\ 필드는\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "tags 字段 必须是最多包含 {0} 项的数组。"
  },
  {
   "en": "Items in tags must be strings of 1 to {0} characters.",
   "es": "Los elementos de tags deben ser cadenas de texto de 1 a {0} caracteres.",
   "ja": "tags の項目は 1~{0} 文字の文字列である必要があります。",
   "ko": "tags 항목은 1~{0}자 문자열이어야 합니다.",
   "re": "^tags\\ 항목은\\ 1\\~(.+?)자\\ 문자열이어야\\ 합니다\\.$",
   "zh": "tags 的项必须是 1~{0} 个字符的字符串。"
  },
  {
   "en": "target must be one of {0}.",
   "es": "target debe ser uno de {0}.",
   "ja": "target は {0} のいずれかである必要があります。",
   "ko": "target 은 {0} 중 하나여야 합니다.",
   "re": "^target\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "target 必须是 {0} 之一。"
  },
  {
   "en": "targetStage must be one of {0}.",
   "es": "targetStage debe ser uno de {0}.",
   "ja": "targetStage は {0} のいずれかである必要があります。",
   "ko": "targetStage 는 {0} 중 하나여야 합니다.",
   "re": "^targetStage\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "targetStage 必须是 {0} 之一。"
  },
  {
   "en": "targets must not exceed {0} items.",
   "es": "targets no puede superar los {0} elementos.",
   "ja": "targets は {0} 件を超えることはできません。",
   "ko": "targets 는 {0}개를 넘을 수 없습니다.",
   "re": "^targets\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "targets 不能超过 {0} 项。"
  },
  {
   "en": "targets contains a duplicate id '{0}'.",
   "es": "targets contiene un id duplicado '{0}'.",
   "ja": "targets に重複した id '{0}' があります。",
   "ko": "targets 에 중복된 id '{0}' 가 있습니다.",
   "re": "^targets\\ 에\\ 중복된\\ id\\ '(.+?)'\\ 가\\ 있습니다\\.$",
   "zh": "targets 中存在重复的 id '{0}'。"
  },
  {
   "en": "targets[].id must not exceed {0} characters.",
   "es": "targets[].id no puede superar los {0} caracteres.",
   "ja": "targets[].id は {0} 文字を超えることはできません。",
   "ko": "targets[].id 는 {0}자를 넘을 수 없습니다.",
   "re": "^targets\\[\\]\\.id\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "targets[].id 不能超过 {0} 个字符。"
  },
  {
   "en": "task must be one of {0}.",
   "es": "task debe ser uno de {0}.",
   "ja": "task は {0} のいずれかである必要があります。",
   "ko": "task 는 {0} 중 하나여야 합니다.",
   "re": "^task\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "task 必须是 {0} 之一。"
  },
  {
   "en": "taskDatasets must not exceed {0} items.",
   "es": "taskDatasets no puede superar los {0} elementos.",
   "ja": "taskDatasets は {0} 件を超えることはできません。",
   "ko": "taskDatasets 는 {0}개를 넘을 수 없습니다.",
   "re": "^taskDatasets\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "taskDatasets 不能超过 {0} 项。"
  },
  {
   "en": "taskDatasets contains a duplicate key '{0}'.",
   "es": "taskDatasets contiene una clave duplicada '{0}'.",
   "ja": "taskDatasets に重複したキー '{0}' があります。",
   "ko": "taskDatasets 에 중복된 키 '{0}' 이(가) 있습니다.",
   "re": "^taskDatasets\\ 에\\ 중복된\\ 키\\ '(.+?)'\\ 이\\(가\\)\\ 있습니다\\.$",
   "zh": "taskDatasets 中存在重复的键 '{0}'。"
  },
  {
   "en": "source in taskDatasets must be {0}.",
   "es": "source en taskDatasets debe ser {0}.",
   "ja": "taskDatasets の source は {0} である必要があります。",
   "ko": "taskDatasets 의 source 는 {0} 여야 합니다.",
   "re": "^taskDatasets\\ 의\\ source\\ 는\\ (.+?)\\ 여야\\ 합니다\\.$",
   "zh": "taskDatasets 中的 source 必须为 {0}。"
  },
  {
   "en": "taskNames must not exceed {0} items.",
   "es": "taskNames no puede superar los {0} elementos.",
   "ja": "taskNames は {0} 件を超えることはできません。",
   "ko": "taskNames 는 {0}개를 넘을 수 없습니다.",
   "re": "^taskNames\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "taskNames 不能超过 {0} 项。"
  },
  {
   "en": "tasks must not exceed {0} items.",
   "es": "tasks no puede superar los {0} elementos.",
   "ja": "tasks は {0} 件を超えることはできません。",
   "ko": "tasks 는 {0}개를 넘을 수 없습니다.",
   "re": "^tasks\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "tasks 不能超过 {0} 项。"
  },
  {
   "en": "tasks contains a duplicate id '{0}'.",
   "es": "tasks contiene un id duplicado '{0}'.",
   "ja": "tasks に重複した id '{0}' があります。",
   "ko": "tasks 에 중복된 id '{0}' 가 있습니다.",
   "re": "^tasks\\ 에\\ 중복된\\ id\\ '(.+?)'\\ 가\\ 있습니다\\.$",
   "zh": "tasks 中存在重复的 id '{0}'。"
  },
  {
   "en": "tasks contains a duplicate value '{0}'.",
   "es": "tasks contiene un valor duplicado '{0}'.",
   "ja": "tasks に重複した値 '{0}' があります。",
   "ko": "tasks 에 중복된 값 '{0}' 이(가) 있습니다.",
   "re": "^tasks\\ 에\\ 중복된\\ 값\\ '(.+?)'\\ 이\\(가\\)\\ 있습니다\\.$",
   "zh": "tasks 中存在重复的值 '{0}'。"
  },
  {
   "en": "text must not exceed {0} bytes in UTF-8.",
   "es": "text no puede superar los {0} bytes en UTF-8.",
   "ja": "text は UTF-8 換算で {0} バイトを超えることはできません。",
   "ko": "text 는 UTF-8 기준 {0}바이트를 넘을 수 없습니다.",
   "re": "^text\\ 는\\ UTF\\-8\\ 기준\\ (.+?)바이트를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "text 按 UTF-8 计算不能超过 {0} 字节。"
  },
  {
   "en": "text is limited to {0} characters.",
   "es": "text tiene un límite de {0} caracteres.",
   "ja": "text の上限は {0} 文字です。",
   "ko": "text 는 {0}자 상한입니다.",
   "re": "^text\\ 는\\ (.+?)자\\ 상한입니다\\.$",
   "zh": "text 上限为 {0} 个字符。"
  },
  {
   "en": "tool-service rejected the request ({0}){1}",
   "es": "tool-service rechazó la solicitud ({0}){1}",
   "ja": "tool-service が拒否しました({0}){1}",
   "ko": "tool-service 가 거절했습니다({0}){1}",
   "re": "^tool\\-service\\ 가\\ 거절했습니다\\((.+?)\\)(.+?)$",
   "zh": "tool-service 已拒绝({0}){1}"
  },
  {
   "en": "tool-service is not responding ({0}).",
   "es": "tool-service no responde ({0}).",
   "ja": "tool-service が応答しません({0})。",
   "ko": "tool-service 가 응답하지 않습니다({0}).",
   "re": "^tool\\-service\\ 가\\ 응답하지\\ 않습니다\\((.+?)\\)\\.$",
   "zh": "tool-service 无响应({0})。"
  },
  {
   "en": "tools must be an array of up to {0} items.",
   "es": "tools debe ser un arreglo de hasta {0} elementos.",
   "ja": "tools は最大 {0} 件の配列である必要があります。",
   "ko": "tools 는 {0}개까지의 배열이어야 합니다.",
   "re": "^tools\\ 는\\ (.+?)개까지의\\ 배열이어야\\ 합니다\\.$",
   "zh": "tools 必须是最多包含 {0} 项的数组。"
  },
  {
   "en": "tools must not exceed {0} items.",
   "es": "tools no puede superar los {0} elementos.",
   "ja": "tools は {0} 件を超えることはできません。",
   "ko": "tools 는 {0}개를 넘을 수 없습니다.",
   "re": "^tools\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "tools 不能超过 {0} 项。"
  },
  {
   "en": "training-service call failed: {0}",
   "es": "Error al llamar a training-service: {0}",
   "ja": "training-service の呼び出しに失敗しました: {0}",
   "ko": "training-service 호출 실패: {0}",
   "re": "^training\\-service\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "调用 training-service 失败:{0}"
  },
  {
   "en": "type must be one of {0}.",
   "es": "type debe ser uno de {0}.",
   "ja": "type は {0} のいずれかである必要があります。",
   "ko": "type 값은 {0} 중 하나여야 합니다.",
   "re": "^type\\ 값은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "type 必须是 {0} 之一。"
  },
  {
   "en": "type must be one of {0}, and id is required.",
   "es": "type debe ser uno de {0} y se requiere id.",
   "ja": "type は {0} のいずれかである必要があり、id も必要です。",
   "ko": "type 은 {0} 중 하나, id 가 필요합니다.",
   "re": "^type\\ 은\\ (.+?)\\ 중\\ 하나,\\ id\\ 가\\ 필요합니다\\.$",
   "zh": "type 必须是 {0} 之一,并且需要 id。"
  },
  {
   "en": "type must be one of {0}.",
   "es": "type debe ser uno de {0}.",
   "ja": "type は {0} のいずれかである必要があります。",
   "ko": "type 은 {0} 중 하나여야 합니다.",
   "re": "^type\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "type 必须是 {0} 之一。"
  },
  {
   "en": "The type field must be {0}.",
   "es": "El campo type debe ser {0}.",
   "ja": "type フィールド は {0} である必要があります。",
   "ko": "type 필드는 {0} 이어야 합니다.",
   "re": "^type\\ 필드는\\ (.+?)\\ 이어야\\ 합니다\\.$",
   "zh": "type 字段 必须为 {0}。"
  },
  {
   "en": "userContent is limited to {0} characters.",
   "es": "userContent tiene un límite de {0} caracteres.",
   "ja": "userContent の上限は {0} 文字です。",
   "ko": "userContent 는 {0}자 상한입니다.",
   "re": "^userContent\\ 는\\ (.+?)자\\ 상한입니다\\.$",
   "zh": "userContent 上限为 {0} 个字符。"
  },
  {
   "en": "userId must not exceed {0} characters.",
   "es": "userId no puede superar los {0} caracteres.",
   "ja": "userId は {0} 文字を超えることはできません。",
   "ko": "userId 는 {0}자를 넘을 수 없습니다.",
   "re": "^userId\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "userId 不能超过 {0} 个字符。"
  },
  {
   "en": "versions must not exceed {0} items.",
   "es": "versions no puede superar los {0} elementos.",
   "ja": "versions は {0} 件を超えることはできません。",
   "ko": "versions 는 {0}개를 넘을 수 없습니다.",
   "re": "^versions\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "versions 不能超过 {0} 项。"
  },
  {
   "en": "Each item in volumeIds must not exceed {0} characters.",
   "es": "Cada elemento de volumeIds no puede superar los {0} caracteres.",
   "ja": "volumeIds の各項目は {0} 文字を超えることはできません。",
   "ko": "volumeIds 의 각 항목은 {0}자를 넘을 수 없습니다.",
   "re": "^volumeIds\\ 의\\ 각\\ 항목은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "volumeIds 的每一项都不能超过 {0} 个字符。"
  },
  {
   "en": "Restore v{0}",
   "es": "Restaurar v{0}",
   "ja": "v{0} を復元",
   "ko": "v{0} 복원",
   "re": "^v(.+?)\\ 복원$",
   "zh": "恢复 v{0}"
  },
  {
   "en": "webAllowedOrigins must be an array of {0} items or fewer.",
   "es": "webAllowedOrigins debe ser un arreglo de {0} elementos o menos.",
   "ja": "webAllowedOrigins は {0} 件以下の配列である必要があります。",
   "ko": "webAllowedOrigins 는 {0}개 이하 배열이어야 합니다.",
   "re": "^webAllowedOrigins\\ 는\\ (.+?)개\\ 이하\\ 배열이어야\\ 합니다\\.$",
   "zh": "webAllowedOrigins 必须是不超过 {0} 项的数组。"
  },
  {
   "en": "The key '{0}' in workflowInputs is empty, duplicated, or over the limit.",
   "es": "La clave '{0}' de workflowInputs está vacía, duplicada o excede el límite.",
   "ja": "workflowInputs のキー '{0}' が空、重複、または上限超過です。",
   "ko": "workflowInputs 의 key '{0}' 가 비었거나 중복/초과입니다.",
   "re": "^workflowInputs\\ 의\\ key\\ '(.+?)'\\ 가\\ 비었거나\\ 중복/초과입니다\\.$",
   "zh": "workflowInputs 的键 '{0}' 为空、重复或超出上限。"
  },
  {
   "en": "Actions in workflowInputs must be one of {0}.",
   "es": "Las acciones de workflowInputs deben ser una de {0}.",
   "ja": "workflowInputs のアクションは {0} のいずれかである必要があります。",
   "ko": "workflowInputs 의 액션은 {0} 중 하나여야 합니다.",
   "re": "^workflowInputs\\ 의\\ 액션은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "workflowInputs 的操作必须是 {0} 之一。"
  },
  {
   "en": "workflowType must be one of {0}.",
   "es": "workflowType debe ser uno de {0}.",
   "ja": "workflowType は {0} のいずれかである必要があります。",
   "ko": "workflowType 은 {0} 중 하나여야 합니다.",
   "re": "^workflowType\\ 은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "workflowType 必须是 {0} 之一。"
  },
  {
   "en": "workspace.owner must start with '{0}'.",
   "es": "workspace.owner debe comenzar con '{0}'.",
   "ja": "workspace.owner は '{0}' で始まる必要があります。",
   "ko": "workspace.owner 는 '{0}' 로 시작해야 합니다.",
   "re": "^workspace\\.owner\\ 는\\ '(.+?)'\\ 로\\ 시작해야\\ 합니다\\.$",
   "zh": "workspace.owner 必须以 '{0}' 开头。"
  },
  {
   "en": "{0} '{1}' is not in this deployment's configuration and cannot be edited.",
   "es": "{0} '{1}' no está en la configuración de este despliegue y no se puede editar.",
   "ja": "{0} '{1}' はこのデプロイの構成にないため編集できません。",
   "ko": "{0} '{1}' 은(는) 이 배포의 형상에 없어 편집할 수 없습니다.",
   "re": "^(.+?)\\ '(.+?)'\\ 은\\(는\\)\\ 이\\ 배포의\\ 형상에\\ 없어\\ 편집할\\ 수\\ 없습니다\\.$",
   "zh": "{0} '{1}' 不在此部署的配置中,无法编辑。"
  },
  {
   "en": "{0} '{1}' was not found.",
   "es": "No se encontró {0} '{1}'.",
   "ja": "{0} '{1}' が見つかりません。",
   "ko": "{0} '{1}' 을(를) 찾을 수 없습니다.",
   "re": "^(.+?)\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到 {0} '{1}'。"
  },
  {
   "en": "{0} '{1}' is now in {2} status.",
   "es": "{0} '{1}' ha pasado al estado {2}.",
   "ja": "{0} '{1}' が {2} 状態になりました。",
   "ko": "{0} '{1}' 이(가) {2} 상태가 되었습니다.",
   "re": "^(.+?)\\ '(.+?)'\\ 이\\(가\\)\\ (.+?)\\ 상태가\\ 되었습니다\\.$",
   "zh": "{0} '{1}' 已变为 {2} 状态。"
  },
  {
   "en": "{0} {1}: min < max",
   "es": "{0} {1}: mínimo < máximo",
   "ja": "{0} {1}: 最小 < 最大",
   "ko": "{0} {1}: 최소 < 최대",
   "re": "^(.+?)\\ (.+?):\\ 최소\\ <\\ 최대$",
   "zh": "{0} {1}: 最小 < 最大"
  },
  {
   "en": "{0} {1}: both min and max",
   "es": "{0} {1}: mínimo y máximo, ambos",
   "ja": "{0} {1}: 最小・最大の両方",
   "ko": "{0} {1}: 최소·최대 둘 다",
   "re": "^(.+?)\\ (.+?):\\ 최소·최대\\ 둘\\ 다$",
   "zh": "{0} {1}: 最小值和最大值都需要"
  },
  {
   "en": "{0} — however, saving the credentials failed: {1}",
   "es": "{0} — sin embargo, no se pudieron guardar las credenciales: {1}",
   "ja": "{0} — ただし、認証情報の保存に失敗しました: {1}",
   "ko": "{0} — 다만 자격 저장 실패: {1}",
   "re": "^(.+?)\\ —\\ 다만\\ 자격\\ 저장\\ 실패:\\ (.+?)$",
   "zh": "{0} — 但保存凭据失败:{1}"
  },
  {
   "en": "The transition from {0} to {1} is not allowed.",
   "es": "La transición de {0} a {1} no está permitida.",
   "ja": "{0} → {1} は許可されていない状態遷移です。",
   "ko": "{0} → {1} 는 허용되지 않는 상태 전이입니다.",
   "re": "^(.+?)\\ →\\ (.+?)\\ 는\\ 허용되지\\ 않는\\ 상태\\ 전이입니다\\.$",
   "zh": "不允许从 {0} 转换为 {1}。"
  },
  {
   "en": "{0} is not configured.",
   "es": "{0} no está configurado.",
   "ja": "{0} が設定されていません。",
   "ko": "{0} 가 설정되지 않았습니다.",
   "re": "^(.+?)\\ 가\\ 설정되지\\ 않았습니다\\.$",
   "zh": "未设置 {0}。"
  },
  {
   "en": "{0} is invalid.",
   "es": "{0} no es válido.",
   "ja": "{0} が正しくありません。",
   "ko": "{0} 가 올바르지 않습니다.",
   "re": "^(.+?)\\ 가\\ 올바르지\\ 않습니다\\.$",
   "zh": "{0} 无效。"
  },
  {
   "en": "{0} is required.",
   "es": "Se requiere {0}.",
   "ja": "{0} が必要です。",
   "ko": "{0} 가 필요합니다.",
   "re": "^(.+?)\\ 가\\ 필요합니다\\.$",
   "zh": "需要 {0}。"
  },
  {
   "en": "{0} must be at least 0.",
   "es": "{0} debe ser como mínimo 0.",
   "ja": "{0} は 0 以上である必要があります。",
   "ko": "{0} 값은 0 이상이어야 합니다.",
   "re": "^(.+?)\\ 값은\\ 0\\ 이상이어야\\ 합니다\\.$",
   "zh": "{0} 必须大于或等于 0。"
  },
  {
   "en": "{0} must be at least 1.",
   "es": "{0} debe ser como mínimo 1.",
   "ja": "{0} は 1 以上である必要があります。",
   "ko": "{0} 값은 1 이상이어야 합니다.",
   "re": "^(.+?)\\ 값은\\ 1\\ 이상이어야\\ 합니다\\.$",
   "zh": "{0} 必须大于或等于 1。"
  },
  {
   "en": "{0} must be an ISO-8601 date-time. Example: 2026-07-28T00:00:00Z",
   "es": "{0} debe ser una fecha y hora ISO-8601. Ejemplo: 2026-07-28T00:00:00Z",
   "ja": "{0} は ISO-8601 形式の日時である必要があります。例: 2026-07-28T00:00:00Z",
   "ko": "{0} 값은 ISO-8601 날짜/시각이어야 합니다. 예: 2026-07-28T00:00:00Z",
   "re": "^(.+?)\\ 값은\\ ISO\\-8601\\ 날짜/시각이어야\\ 합니다\\.\\ 예:\\ 2026\\-07\\-28T00:00:00Z$",
   "zh": "{0} 必须是 ISO-8601 日期时间。例如:2026-07-28T00:00:00Z"
  },
  {
   "en": "{0} must be true or false.",
   "es": "{0} debe ser true o false.",
   "ja": "{0} は true または false である必要があります。",
   "ko": "{0} 값은 true 또는 false 여야 합니다.",
   "re": "^(.+?)\\ 값은\\ true\\ 또는\\ false\\ 여야\\ 합니다\\.$",
   "zh": "{0} 必须是 true 或 false。"
  },
  {
   "en": "{0} must be between {1} and {2}.",
   "es": "{0} debe estar entre {1} y {2}.",
   "ja": "{0} は {1} から {2} の範囲である必要があります。",
   "ko": "{0} 값은 {1} 이상 {2} 이하여야 합니다.",
   "re": "^(.+?)\\ 값은\\ (.+?)\\ 이상\\ (.+?)\\ 이하여야\\ 합니다\\.$",
   "zh": "{0} 必须在 {1} 到 {2} 之间。"
  },
  {
   "en": "{0} must be at least {1}.",
   "es": "{0} debe ser como mínimo {1}.",
   "ja": "{0} は {1} 以上である必要があります。",
   "ko": "{0} 값은 {1} 이상이어야 합니다.",
   "re": "^(.+?)\\ 값은\\ (.+?)\\ 이상이어야\\ 합니다\\.$",
   "zh": "{0} 必须大于或等于 {1}。"
  },
  {
   "en": "{0} must be at most {1}.",
   "es": "{0} debe ser como máximo {1}.",
   "ja": "{0} は {1} 以下である必要があります。",
   "ko": "{0} 값은 {1} 이하여야 합니다.",
   "re": "^(.+?)\\ 값은\\ (.+?)\\ 이하여야\\ 합니다\\.$",
   "zh": "{0} 必须小于或等于 {1}。"
  },
  {
   "en": "{0} must be one of {1}.",
   "es": "{0} debe ser uno de {1}.",
   "ja": "{0} は {1} のいずれかである必要があります。",
   "ko": "{0} 값은 {1} 중 하나여야 합니다.",
   "re": "^(.+?)\\ 값은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "{0} 必须是 {1} 之一。"
  },
  {
   "en": "{0} must be between {1} and {2}.",
   "es": "{0} debe estar entre {1} y {2}.",
   "ja": "{0} は {1} から {2} の範囲である必要があります。",
   "ko": "{0} 값은 {1}~{2} 범위여야 합니다.",
   "re": "^(.+?)\\ 값은\\ (.+?)\\~(.+?)\\ 범위여야\\ 합니다\\.$",
   "zh": "{0} 必须在 {1} 到 {2} 之间。"
  },
  {
   "en": "{0} must not exceed {1} characters.",
   "es": "{0} no puede superar los {1} caracteres.",
   "ja": "{0} は {1} 文字を超えることはできません。",
   "ko": "{0} 값은 {1}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 값은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能超过 {1} 个字符。"
  },
  {
   "en": "{0} must be an integer.",
   "es": "{0} debe ser un entero.",
   "ja": "{0} は整数である必要があります。",
   "ko": "{0} 값은 정수여야 합니다.",
   "re": "^(.+?)\\ 값은\\ 정수여야\\ 합니다\\.$",
   "zh": "{0} 必须是整数。"
  },
  {
   "en": "{0} cannot be parsed as an ISO-8601 date-time.",
   "es": "No se puede interpretar {0} como una fecha y hora ISO-8601.",
   "ja": "{0} を ISO-8601 形式の日時として解釈できません。",
   "ko": "{0} 값을 ISO-8601 일시로 해석할 수 없습니다.",
   "re": "^(.+?)\\ 값을\\ ISO\\-8601\\ 일시로\\ 해석할\\ 수\\ 없습니다\\.$",
   "zh": "无法将 {0} 解析为 ISO-8601 日期时间。"
  },
  {
   "en": "{0} is outside the INT range.",
   "es": "{0} está fuera del rango INT.",
   "ja": "{0} が INT の範囲を超えています。",
   "ko": "{0} 값이 INT 범위를 벗어납니다.",
   "re": "^(.+?)\\ 값이\\ INT\\ 범위를\\ 벗어납니다\\.$",
   "zh": "{0} 超出 INT 范围。"
  },
  {
   "en": "{0} is outside the allowed range.",
   "es": "{0} está fuera del rango permitido.",
   "ja": "{0} が許容範囲を超えています。",
   "ko": "{0} 값이 허용 범위를 벗어났습니다.",
   "re": "^(.+?)\\ 값이\\ 허용\\ 범위를\\ 벗어났습니다\\.$",
   "zh": "{0} 超出允许范围。"
  },
  {
   "en": "The {0} path is invalid.",
   "es": "La ruta {0} no es válida.",
   "ja": "{0} パスが正しくありません。",
   "ko": "{0} 경로가 올바르지 않습니다.",
   "re": "^(.+?)\\ 경로가\\ 올바르지\\ 않습니다\\.$",
   "zh": "{0} 路径无效。"
  },
  {
   "en": "{0} must be a number of 0 or greater.",
   "es": "{0} debe ser un número igual o mayor que 0.",
   "ja": "{0} は 0 以上の数値である必要があります。",
   "ko": "{0} 는 0 이상의 숫자.",
   "re": "^(.+?)\\ 는\\ 0\\ 이상의\\ 숫자\\.$",
   "zh": "{0} 必须是大于或等于 0 的数字。"
  },
  {
   "en": "{0} must not exceed 64 characters.",
   "es": "{0} no puede superar los 64 caracteres.",
   "ja": "{0} は 64 文字を超えることはできません。",
   "ko": "{0} 는 64자를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 는\\ 64자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能超过 64 个字符。"
  },
  {
   "en": "{0} must have 8 items or fewer.",
   "es": "{0} debe tener 8 elementos o menos.",
   "ja": "{0} は 8 件以下である必要があります。",
   "ko": "{0} 는 8개 이하여야 합니다.",
   "re": "^(.+?)\\ 는\\ 8개\\ 이하여야\\ 합니다\\.$",
   "zh": "{0} 不得超过 8 项。"
  },
  {
   "en": "{0} must be an ISO 8601 date-time.",
   "es": "{0} debe ser una fecha y hora ISO 8601.",
   "ja": "{0} は ISO 8601 形式の日時である必要があります。",
   "ko": "{0} 는 ISO 8601 시각이어야 합니다.",
   "re": "^(.+?)\\ 는\\ ISO\\ 8601\\ 시각이어야\\ 합니다\\.$",
   "zh": "{0} 必须是 ISO 8601 日期时间。"
  },
  {
   "en": "{0} must be an ISO date (YYYY-MM-DD) or date-time (YYYY-MM-DDTHH:MM:SS[Z|±HH:MM]).",
   "es": "{0} debe ser una fecha ISO (YYYY-MM-DD) o una fecha y hora (YYYY-MM-DDTHH:MM:SS[Z|±HH:MM]).",
   "ja": "{0} は ISO 日付(YYYY-MM-DD)または日時(YYYY-MM-DDTHH:MM:SS[Z|±HH:MM])である必要があります。",
   "ko": "{0} 는 ISO 날짜(YYYY-MM-DD) 또는 시각(YYYY-MM-DDTHH:MM:SS[Z|±HH:MM])이어야 합니다.",
   "re": "^(.+?)\\ 는\\ ISO\\ 날짜\\(YYYY\\-MM\\-DD\\)\\ 또는\\ 시각\\(YYYY\\-MM\\-DDTHH:MM:SS\\[Z\\|±HH:MM\\]\\)이어야\\ 합니다\\.$",
   "zh": "{0} 必须是 ISO 日期(YYYY-MM-DD)或日期时间(YYYY-MM-DDTHH:MM:SS[Z|±HH:MM])。"
  },
  {
   "en": "{0} must be an ISO 8601 date-time.",
   "es": "{0} debe ser una fecha y hora ISO 8601.",
   "ja": "{0} は ISO 8601 形式の日時である必要があります。",
   "ko": "{0} 는 ISO8601 시각이어야 합니다.",
   "re": "^(.+?)\\ 는\\ ISO8601\\ 시각이어야\\ 합니다\\.$",
   "zh": "{0} 必须是 ISO 8601 日期时间。"
  },
  {
   "en": "{0} must be a boolean.",
   "es": "{0} debe ser un booleano.",
   "ja": "{0} は真偽値である必要があります。",
   "ko": "{0} 는 boolean 이어야 합니다.",
   "re": "^(.+?)\\ 는\\ boolean\\ 이어야\\ 합니다\\.$",
   "zh": "{0} 必须是布尔值。"
  },
  {
   "en": "{0} requires a clientSecret.",
   "es": "{0} requiere un clientSecret.",
   "ja": "{0} には clientSecret が必要です。",
   "ko": "{0} 는 clientSecret 이 필요합니다.",
   "re": "^(.+?)\\ 는\\ clientSecret\\ 이\\ 필요합니다\\.$",
   "zh": "{0} 需要 clientSecret。"
  },
  {
   "en": "{0} must be in k8s quantity format (e.g. 500m, 2, 512Mi, 4Gi).",
   "es": "{0} debe tener formato k8s quantity (p. ej.: 500m, 2, 512Mi, 4Gi).",
   "ja": "{0} は k8s quantity 形式である必要があります(例: 500m, 2, 512Mi, 4Gi)。",
   "ko": "{0} 는 k8s quantity 형식이어야 합니다(예: 500m, 2, 512Mi, 4Gi).",
   "re": "^(.+?)\\ 는\\ k8s\\ quantity\\ 형식이어야\\ 합니다\\(예:\\ 500m,\\ 2,\\ 512Mi,\\ 4Gi\\)\\.$",
   "zh": "{0} 必须是 k8s quantity 格式(例如:500m, 2, 512Mi, 4Gi)。"
  },
  {
   "en": "{0} must be true or false.",
   "es": "{0} debe ser true o false.",
   "ja": "{0} は true または false である必要があります。",
   "ko": "{0} 는 true/false 여야 합니다.",
   "re": "^(.+?)\\ 는\\ true/false\\ 여야\\ 합니다\\.$",
   "zh": "{0} 必须是 true 或 false。"
  },
  {
   "en": "{0} is true or false.",
   "es": "{0} es true o false.",
   "ja": "{0} は true または false です。",
   "ko": "{0} 는 true/false 입니다.",
   "re": "^(.+?)\\ 는\\ true/false\\ 입니다\\.$",
   "zh": "{0} 为 true 或 false。"
  },
  {
   "en": "{0} must be one of {1}.",
   "es": "{0} debe ser uno de {1}.",
   "ja": "{0} は {1} のいずれかである必要があります。",
   "ko": "{0} 는 {1} 중 하나여야 합니다.",
   "re": "^(.+?)\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "{0} 必须是 {1} 之一。"
  },
  {
   "en": "{0} is one of {1}.",
   "es": "{0} es uno de {1}.",
   "ja": "{0} は {1} のいずれかです。",
   "ko": "{0} 는 {1} 중 하나입니다.",
   "re": "^(.+?)\\ 는\\ (.+?)\\ 중\\ 하나입니다\\.$",
   "zh": "{0} 为 {1} 之一。"
  },
  {
   "en": "{0} must be between {1} and {2}.",
   "es": "{0} debe estar entre {1} y {2}.",
   "ja": "{0} は {1} から {2} の範囲である必要があります。",
   "ko": "{0} 는 {1}~{2} 범위여야 합니다.",
   "re": "^(.+?)\\ 는\\ (.+?)\\~(.+?)\\ 범위여야\\ 합니다\\.$",
   "zh": "{0} 必须在 {1} 到 {2} 之间。"
  },
  {
   "en": "{0} must be between {1} and {2}.",
   "es": "{0} debe estar entre {1} y {2}.",
   "ja": "{0} は {1} から {2} の範囲である必要があります。",
   "ko": "{0} 는 {1}~{2} 사이여야 합니다.",
   "re": "^(.+?)\\ 는\\ (.+?)\\~(.+?)\\ 사이여야\\ 합니다\\.$",
   "zh": "{0} 必须在 {1} 到 {2} 之间。"
  },
  {
   "en": "{0} is an integer from {1} to {2}.",
   "es": "{0} es un entero de {1} a {2}.",
   "ja": "{0} は {1}~{2} の整数です。",
   "ko": "{0} 는 {1}~{2} 정수입니다.",
   "re": "^(.+?)\\ 는\\ (.+?)\\~(.+?)\\ 정수입니다\\.$",
   "zh": "{0} 为 {1}~{2} 的整数。"
  },
  {
   "en": "{0}: {1} to {2}.",
   "es": "{0}: de {1} a {2}.",
   "ja": "{0} は {1}~{2} です。",
   "ko": "{0} 는 {1}~{2}.",
   "re": "^(.+?)\\ 는\\ (.+?)\\~(.+?)\\.$",
   "zh": "{0} 为 {1}~{2}。"
  },
  {
   "en": "{0} must have {1} items or fewer.",
   "es": "{0} debe tener {1} elementos o menos.",
   "ja": "{0} は {1} 件以下である必要があります。",
   "ko": "{0} 는 {1}개 이하여야 합니다.",
   "re": "^(.+?)\\ 는\\ (.+?)개\\ 이하여야\\ 합니다\\.$",
   "zh": "{0} 不得超过 {1} 项。"
  },
  {
   "en": "{0} allows up to {1} items.",
   "es": "{0} admite hasta {1} elementos.",
   "ja": "{0} は {1} 件までです。",
   "ko": "{0} 는 {1}개까지입니다.",
   "re": "^(.+?)\\ 는\\ (.+?)개까지입니다\\.$",
   "zh": "{0} 最多 {1} 项。"
  },
  {
   "en": "{0} must not exceed {1} items.",
   "es": "{0} no puede superar los {1} elementos.",
   "ja": "{0} は {1} 件を超えることはできません。",
   "ko": "{0} 는 {1}개를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能超过 {1} 项。"
  },
  {
   "en": "{0} must be a string of {1} characters or fewer.",
   "es": "{0} debe ser una cadena de {1} caracteres o menos.",
   "ja": "{0} は {1} 文字以下の文字列である必要があります。",
   "ko": "{0} 는 {1}자 이하 문자열이어야 합니다.",
   "re": "^(.+?)\\ 는\\ (.+?)자\\ 이하\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 必须是不超过 {1} 个字符的字符串。"
  },
  {
   "en": "{0} must be {1} characters or fewer.",
   "es": "{0} debe tener {1} caracteres o menos.",
   "ja": "{0} は {1} 文字以下にしてください。",
   "ko": "{0} 는 {1}자 이하여야 합니다.",
   "re": "^(.+?)\\ 는\\ (.+?)자\\ 이하여야\\ 합니다\\.$",
   "zh": "{0} 不得超过 {1} 个字符。"
  },
  {
   "en": "{0} must be an object.",
   "es": "{0} debe ser un objeto.",
   "ja": "{0} はオブジェクトである必要があります。",
   "ko": "{0} 는 객체여야 합니다.",
   "re": "^(.+?)\\ 는\\ 객체여야\\ 합니다\\.$",
   "zh": "{0} 必须是对象。"
  },
  {
   "en": "{0} requires a namespace.",
   "es": "{0} requiere un espacio de nombres.",
   "ja": "{0} にはネームスペースが必要です。",
   "ko": "{0} 는 네임스페이스가 필요합니다.",
   "re": "^(.+?)\\ 는\\ 네임스페이스가\\ 필요합니다\\.$",
   "zh": "{0} 需要命名空间。"
  },
  {
   "en": "{0} cannot be changed after registration.",
   "es": "{0} no se puede cambiar después del registro.",
   "ja": "{0} は登録後に変更できません。",
   "ko": "{0} 는 등록 후 변경할 수 없습니다.",
   "re": "^(.+?)\\ 는\\ 등록\\ 후\\ 변경할\\ 수\\ 없습니다\\.$",
   "zh": "{0} 注册后不能更改。"
  },
  {
   "en": "{0} must be an array of strings (letters, digits, . : _ -, up to 128 characters).",
   "es": "{0} debe ser un arreglo de cadenas de texto (letras, números, . : _ -, hasta 128 caracteres).",
   "ja": "{0} は文字列の配列である必要があります(英数字・. : _ -、128 文字以内)。",
   "ko": "{0} 는 문자열 배열이어야 합니다(영문 · 숫자 · . : _ -, 128자 이내).",
   "re": "^(.+?)\\ 는\\ 문자열\\ 배열이어야\\ 합니다\\(영문\\ ·\\ 숫자\\ ·\\ \\.\\ :\\ _\\ \\-,\\ 128자\\ 이내\\)\\.$",
   "zh": "{0} 必须是字符串数组(字母、数字、. : _ -,128 个字符以内)。"
  },
  {
   "en": "{0} must be an array of strings.",
   "es": "{0} debe ser un arreglo de cadenas de texto.",
   "ja": "{0} は文字列の配列である必要があります。",
   "ko": "{0} 는 문자열 배열이어야 합니다.",
   "re": "^(.+?)\\ 는\\ 문자열\\ 배열이어야\\ 합니다\\.$",
   "zh": "{0} 必须是字符串数组。"
  },
  {
   "en": "{0} must be a string.",
   "es": "{0} debe ser una cadena de texto.",
   "ja": "{0} は文字列である必要があります。",
   "ko": "{0} 는 문자열이어야 합니다.",
   "re": "^(.+?)\\ 는\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 必须是字符串。"
  },
  {
   "en": "{0} must be a list of non-empty strings.",
   "es": "{0} debe ser una lista de cadenas de texto no vacías.",
   "ja": "{0} は空でない文字列のリストである必要があります。",
   "ko": "{0} 는 비어 있지 않은 문자열 목록이어야 합니다.",
   "re": "^(.+?)\\ 는\\ 비어\\ 있지\\ 않은\\ 문자열\\ 목록이어야\\ 합니다\\.$",
   "zh": "{0} 必须是非空字符串列表。"
  },
  {
   "en": "{0} must be a number.",
   "es": "{0} debe ser un número.",
   "ja": "{0} は数値である必要があります。",
   "ko": "{0} 는 숫자여야 합니다.",
   "re": "^(.+?)\\ 는\\ 숫자여야\\ 합니다\\.$",
   "zh": "{0} 必须是数字。"
  },
  {
   "en": "{0} must be 1 to 63 characters of lowercase letters, digits and underscores, starting with a lowercase letter (e.g. patient_vitals).",
   "es": "{0} debe tener de 1 a 63 caracteres entre minúsculas, números y guiones bajos, comenzando con una minúscula (p. ej.: patient_vitals).",
   "ja": "{0} は英小文字で始まる、英小文字・数字・アンダースコアの 1~63 文字である必要があります(例: patient_vitals)。",
   "ko": "{0} 는 영문 소문자로 시작하는 영문 소문자·숫자·밑줄 1~63자여야 합니다(예: patient_vitals).",
   "re": "^(.+?)\\ 는\\ 영문\\ 소문자로\\ 시작하는\\ 영문\\ 소문자·숫자·밑줄\\ 1\\~63자여야\\ 합니다\\(예:\\ patient_vitals\\)\\.$",
   "zh": "{0} 必须以小写字母开头,由小写字母、数字和下划线组成,长度为 1~63 个字符(例如:patient_vitals)。"
  },
  {
   "en": "{0} cannot be changed through this endpoint (hidden via POST /posts/{{postId}}/hidden, views via POST /posts/{{postId}}/views).",
   "es": "{0} no se puede cambiar mediante este endpoint (hidden con POST /posts/{{postId}}/hidden, views con POST /posts/{{postId}}/views).",
   "ja": "{0} はこのエンドポイントでは変更できません(hidden は POST /posts/{{postId}}/hidden、views は POST /posts/{{postId}}/views)。",
   "ko": "{0} 는 이 엔드포인트로 바꿀 수 없습니다(hidden 은 POST /posts/{{postId}}/hidden, views 는 POST /posts/{{postId}}/views).",
   "re": "^(.+?)\\ 는\\ 이\\ 엔드포인트로\\ 바꿀\\ 수\\ 없습니다\\(hidden\\ 은\\ POST\\ /posts/\\{postId\\}/hidden,\\ views\\ 는\\ POST\\ /posts/\\{postId\\}/views\\)\\.$",
   "zh": "{0} 不能通过此端点更改(hidden 请使用 POST /posts/{{postId}}/hidden,views 请使用 POST /posts/{{postId}}/views)。"
  },
  {
   "en": "{0} is saved through the dedicated endpoints (PUT /workflows/{{dagId}}/graph · /flow).",
   "es": "{0} se guarda mediante los endpoints dedicados (PUT /workflows/{{dagId}}/graph · /flow).",
   "ja": "{0} は専用エンドポイント(PUT /workflows/{{dagId}}/graph · /flow)で保存します。",
   "ko": "{0} 는 전용 엔드포인트(PUT /workflows/{{dagId}}/graph · /flow)로 저장합니다.",
   "re": "^(.+?)\\ 는\\ 전용\\ 엔드포인트\\(PUT\\ /workflows/\\{dagId\\}/graph\\ ·\\ /flow\\)로\\ 저장합니다\\.$",
   "zh": "{0} 通过专用端点(PUT /workflows/{{dagId}}/graph · /flow)保存。"
  },
  {
   "en": "{0} must be an integer.",
   "es": "{0} debe ser un entero.",
   "ja": "{0} は整数である必要があります。",
   "ko": "{0} 는 정수여야 합니다.",
   "re": "^(.+?)\\ 는\\ 정수여야\\ 합니다\\.$",
   "zh": "{0} 必须是整数。"
  },
  {
   "en": "{0} allows at most 1 row (radio selection in the form).",
   "es": "{0} admite como máximo 1 fila (selección de botón de opción en el formulario).",
   "ja": "{0} は最大 1 行です(フォームのラジオ選択)。",
   "ko": "{0} 는 최대 1행입니다(폼의 radio 선택).",
   "re": "^(.+?)\\ 는\\ 최대\\ 1행입니다\\(폼의\\ radio\\ 선택\\)\\.$",
   "zh": "{0} 最多 1 行(表单中的单选)。"
  },
  {
   "en": "{0} must have at least one.",
   "es": "{0} debe tener al menos uno.",
   "ja": "{0} は 1 つ以上である必要があります。",
   "ko": "{0} 는 하나 이상이어야 합니다.",
   "re": "^(.+?)\\ 는\\ 하나\\ 이상이어야\\ 합니다\\.$",
   "zh": "{0} 至少需要一个。"
  },
  {
   "en": "This image cannot be used as a {0} runtime image (check the tag and usage status in Image Management).",
   "es": "Esta imagen no se puede usar como imagen de runtime de {0} (compruebe la etiqueta y el estado de uso en Gestión de imágenes).",
   "ja": "このイメージは {0} のランタイムイメージとして使用できません(イメージ管理でタグと使用可否を確認してください)。",
   "ko": "{0} 런타임 이미지로 쓸 수 없는 이미지입니다(이미지 관리의 태그·사용 여부 확인).",
   "re": "^(.+?)\\ 런타임\\ 이미지로\\ 쓸\\ 수\\ 없는\\ 이미지입니다\\(이미지\\ 관리의\\ 태그·사용\\ 여부\\ 확인\\)\\.$",
   "zh": "此镜像不能用作 {0} 运行时镜像(请在镜像管理中检查标签和启用状态)。"
  },
  {
   "en": "Failed to read {0}: {1}",
   "es": "No se pudo leer {0}: {1}",
   "ja": "{0} を読み取れませんでした: {1}",
   "ko": "{0} 를 읽지 못했습니다: {1}",
   "re": "^(.+?)\\ 를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取 {0}:{1}"
  },
  {
   "en": "{0} is out of range.",
   "es": "{0} está fuera de rango.",
   "ja": "{0} が範囲外です。",
   "ko": "{0} 범위를 벗어났습니다.",
   "re": "^(.+?)\\ 범위를\\ 벗어났습니다\\.$",
   "zh": "{0} 超出范围。"
  },
  {
   "en": "This is the {0} cost statement — total {1}. The PDF is attached.",
   "es": "Este es el estado de costos de {0} — total {1}. Se adjunta el PDF.",
   "ja": "{0} の費用精算書です — 合計 {1}。PDF を添付しました。",
   "ko": "{0} 비용 정산서입니다 — 합계 {1}. PDF 를 첨부했습니다.",
   "re": "^(.+?)\\ 비용\\ 정산서입니다\\ —\\ 합계\\ (.+?)\\.\\ PDF\\ 를\\ 첨부했습니다\\.$",
   "zh": "这是 {0} 的费用结算单 — 合计 {1}。已附上 PDF。"
  },
  {
   "en": "An export request in {0} status cannot be resubmitted.",
   "es": "Una solicitud de exportación en estado {0} no se puede volver a enviar.",
   "ja": "{0} 状態の持ち出し申請は再申請できません。",
   "ko": "{0} 상태의 반출 요청은 다시 올릴 수 없습니다.",
   "re": "^(.+?)\\ 상태의\\ 반출\\ 요청은\\ 다시\\ 올릴\\ 수\\ 없습니다\\.$",
   "zh": "处于 {0} 状态的导出申请无法重新提交。"
  },
  {
   "en": "An export request in {0} status cannot be cancelled.",
   "es": "Una solicitud de exportación en estado {0} no se puede cancelar.",
   "ja": "{0} 状態の持ち出し申請はキャンセルできません。",
   "ko": "{0} 상태의 반출 요청은 취소할 수 없습니다.",
   "re": "^(.+?)\\ 상태의\\ 반출\\ 요청은\\ 취소할\\ 수\\ 없습니다\\.$",
   "zh": "处于 {0} 状态的导出申请无法取消。"
  },
  {
   "en": "A {0} settings object is required.",
   "es": "Se requiere un objeto de configuración de {0}.",
   "ja": "{0} の設定オブジェクトが必要です。",
   "ko": "{0} 설정 객체가 필요합니다.",
   "re": "^(.+?)\\ 설정\\ 객체가\\ 필요합니다\\.$",
   "zh": "需要 {0} 设置对象。"
  },
  {
   "en": "Metrics available for the {0} set: {1}",
   "es": "Métricas disponibles para el conjunto {0}: {1}",
   "ja": "{0} セットで使用できる指標: {1}",
   "ko": "{0} 세트에 쓸 수 있는 지표: {1}",
   "re": "^(.+?)\\ 세트에\\ 쓸\\ 수\\ 있는\\ 지표:\\ (.+?)$",
   "zh": "{0} 集可用的指标:{1}"
  },
  {
   "en": "The {0} simulator cannot be requested yet (coming soon — {1}).",
   "es": "El simulador {0} aún no se puede solicitar (en preparación — {1}).",
   "ja": "{0} シミュレーターはまだ申請できません(準備中 — {1})。",
   "ko": "{0} 시뮬레이터는 아직 신청할 수 없습니다(준비 중 — {1}).",
   "re": "^(.+?)\\ 시뮬레이터는\\ 아직\\ 신청할\\ 수\\ 없습니다\\(준비\\ 중\\ —\\ (.+?)\\)\\.$",
   "zh": "{0} 模拟器暂时无法申请(准备中 — {1})。"
  },
  {
   "en": "The {0} simulator does not support synthetic batches.",
   "es": "El simulador {0} no admite lotes sintéticos.",
   "ja": "{0} シミュレーターは合成バッチをサポートしていません。",
   "ko": "{0} 시뮬레이터는 합성 배치를 지원하지 않습니다.",
   "re": "^(.+?)\\ 시뮬레이터는\\ 합성\\ 배치를\\ 지원하지\\ 않습니다\\.$",
   "zh": "{0} 模拟器不支持合成批处理。"
  },
  {
   "en": "{0} failed (status={1}, code={2})",
   "es": "{0} falló (status={1}, code={2})",
   "ja": "{0} に失敗しました (status={1}, code={2})",
   "ko": "{0} 실패 (status={1}, code={2})",
   "re": "^(.+?)\\ 실패\\ \\(status=(.+?),\\ code=(.+?)\\)$",
   "zh": "{0} 失败 (status={1}, code={2})"
  },
  {
   "en": "{0} failed ({1})",
   "es": "{0} falló ({1})",
   "ja": "{0} に失敗しました({1})",
   "ko": "{0} 실패({1})",
   "re": "^(.+?)\\ 실패\\((.+?)\\)$",
   "zh": "{0} 失败({1})"
  },
  {
   "en": "{0} contains the same name twice: {1}",
   "es": "{0} contiene el mismo nombre dos veces: {1}",
   "ja": "{0} に同じ名前が 2 回あります: {1}",
   "ko": "{0} 에 같은 이름이 두 번 있습니다: {1}",
   "re": "^(.+?)\\ 에\\ 같은\\ 이름이\\ 두\\ 번\\ 있습니다:\\ (.+?)$",
   "zh": "{0} 中有重复的名称:{1}"
  },
  {
   "en": "{0} contains control characters that are not allowed.",
   "es": "{0} contiene caracteres de control no permitidos.",
   "ja": "{0} に使用できない制御文字が含まれています。",
   "ko": "{0} 에 사용할 수 없는 제어문자가 있습니다.",
   "re": "^(.+?)\\ 에\\ 사용할\\ 수\\ 없는\\ 제어문자가\\ 있습니다\\.$",
   "zh": "{0} 包含不允许的控制字符。"
  },
  {
   "en": "Files not in {0}: ",
   "es": "Archivos que no están en {0}: ",
   "ja": "{0} にないファイル: ",
   "ko": "{0} 에 없는 파일: ",
   "re": "^(.+?)\\ 에\\ 없는\\ 파일:\\ $",
   "zh": "{0} 中不存在的文件: "
  },
  {
   "en": "Cannot connect to {0}: {1}",
   "es": "No se puede conectar a {0}: {1}",
   "ja": "{0} に接続できません: {1}",
   "ko": "{0} 에 연결할 수 없습니다: {1}",
   "re": "^(.+?)\\ 에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到 {0}:{1}"
  },
  {
   "en": "{0} contains an invalid column name.",
   "es": "{0} contiene un nombre de columna no válido.",
   "ja": "{0} に正しくないカラム名があります。",
   "ko": "{0} 에 올바르지 않은 컬럼 이름이 있습니다.",
   "re": "^(.+?)\\ 에\\ 올바르지\\ 않은\\ 컬럼\\ 이름이\\ 있습니다\\.$",
   "zh": "{0} 中存在无效的列名。"
  },
  {
   "en": "{0} contains a duplicate dataset id '{1}'.",
   "es": "{0} contiene un id de conjunto de datos duplicado '{1}'.",
   "ja": "{0} に重複したデータセット id '{1}' があります。",
   "ko": "{0} 에 중복된 데이터셋 id '{1}' 이(가) 있습니다.",
   "re": "^(.+?)\\ 에\\ 중복된\\ 데이터셋\\ id\\ '(.+?)'\\ 이\\(가\\)\\ 있습니다\\.$",
   "zh": "{0} 中存在重复的数据集 id '{1}'。"
  },
  {
   "en": "{0} requires nodes and edges arrays.",
   "es": "{0} requiere los arreglos nodes y edges.",
   "ja": "{0} には nodes と edges の配列が必要です。",
   "ko": "{0} 에는 nodes 와 edges 배열이 필요합니다.",
   "re": "^(.+?)\\ 에는\\ nodes\\ 와\\ edges\\ 배열이\\ 필요합니다\\.$",
   "zh": "{0} 需要 nodes 和 edges 数组。"
  },
  {
   "en": "{0} The old vectors were not deleted — please reindex the documents.",
   "es": "{0} Los vectores antiguos no se eliminaron — vuelva a indexar los documentos.",
   "ja": "{0} 古いベクトルは削除していません — ドキュメントを再インデックスしてください。",
   "ko": "{0} 옛 벡터는 지우지 않았습니다 — 문서를 다시 색인해 주세요.",
   "re": "^(.+?)\\ 옛\\ 벡터는\\ 지우지\\ 않았습니다\\ —\\ 문서를\\ 다시\\ 색인해\\ 주세요\\.$",
   "zh": "{0} 旧向量未删除 — 请重新索引文档。"
  },
  {
   "en": "{0} must be between 0 and {1}.",
   "es": "{0} debe estar entre 0 y {1}.",
   "ja": "{0} は 0 から {1} の範囲である必要があります。",
   "ko": "{0} 은(는) 0 이상 {1} 이하여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 0\\ 이상\\ (.+?)\\ 이하여야\\ 합니다\\.$",
   "zh": "{0} 必须在 0 到 {1} 之间。"
  },
  {
   "en": "{0} must be at least 1.",
   "es": "{0} debe ser como mínimo 1.",
   "ja": "{0} は 1 以上である必要があります。",
   "ko": "{0} 은(는) 1 이상이어야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 1\\ 이상이어야\\ 합니다\\.$",
   "zh": "{0} 必须大于或等于 1。"
  },
  {
   "en": "{0} must be an integer from 1 to {1}.",
   "es": "{0} debe ser un entero de 1 a {1}.",
   "ja": "{0} は 1~{1} の整数である必要があります。",
   "ko": "{0} 은(는) 1~{1} 정수여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 1\\~(.+?)\\ 정수여야\\ 합니다\\.$",
   "zh": "{0} 必须是 1~{1} 的整数。"
  },
  {
   "en": "{0} must be in ISO-8601 date-time format.",
   "es": "{0} debe tener formato ISO-8601 date-time.",
   "ja": "{0} は ISO-8601 date-time 形式である必要があります。",
   "ko": "{0} 은(는) ISO-8601 date-time 형식이어야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ ISO\\-8601\\ date\\-time\\ 형식이어야\\ 합니다\\.$",
   "zh": "{0} 必须是 ISO-8601 date-time 格式。"
  },
  {
   "en": "{0} must be an ISO-8601 date/time.",
   "es": "{0} debe ser una fecha/hora ISO-8601.",
   "ja": "{0} は ISO-8601 の日付/時刻である必要があります。",
   "ko": "{0} 은(는) ISO-8601 날짜/시각이어야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ ISO\\-8601\\ 날짜/시각이어야\\ 합니다\\.$",
   "zh": "{0} 必须是 ISO-8601 日期/时间。"
  },
  {
   "en": "Because {0} is {1}, the script to run (scriptId) must be specified.",
   "es": "Como {0} es {1}, debe especificarse el script que se va a ejecutar (scriptId).",
   "ja": "{0} は {1} のため、実行するスクリプト(scriptId)を指定する必要があります。",
   "ko": "{0} 은(는) {1} 라 실행할 스크립트(scriptId)를 지정해야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)\\ 라\\ 실행할\\ 스크립트\\(scriptId\\)를\\ 지정해야\\ 합니다\\.$",
   "zh": "由于 {0} 为 {1},必须指定要运行的脚本(scriptId)。"
  },
  {
   "en": "{0} must not exceed {1} bytes.",
   "es": "{0} no puede superar los {1} bytes.",
   "ja": "{0} は {1} バイトを超えることはできません。",
   "ko": "{0} 은(는) {1} 바이트를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)\\ 바이트를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能超过 {1} 字节。"
  },
  {
   "en": "{0} must be between {1} and {2}.",
   "es": "{0} debe estar entre {1} y {2}.",
   "ja": "{0} は {1} から {2} の範囲である必要があります。",
   "ko": "{0} 은(는) {1} 이상 {2} 이하여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)\\ 이상\\ (.+?)\\ 이하여야\\ 합니다\\.$",
   "zh": "{0} 必须在 {1} 到 {2} 之间。"
  },
  {
   "en": "{0} must be at least {1}.",
   "es": "{0} debe ser como mínimo {1}.",
   "ja": "{0} は {1} 以上である必要があります。",
   "ko": "{0} 은(는) {1} 이상이어야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)\\ 이상이어야\\ 합니다\\.$",
   "zh": "{0} 必须大于或等于 {1}。"
  },
  {
   "en": "{0} must be one of {1}.",
   "es": "{0} debe ser uno de {1}.",
   "ja": "{0} は {1} のいずれかである必要があります。",
   "ko": "{0} 은(는) {1} 중 하나여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "{0} 必须是 {1} 之一。"
  },
  {
   "en": "{0} must be between {1} and {2}.",
   "es": "{0} debe estar entre {1} y {2}.",
   "ja": "{0} は {1} から {2} の範囲である必要があります。",
   "ko": "{0} 은(는) {1}~{2} 범위여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)\\~(.+?)\\ 범위여야\\ 합니다\\.$",
   "zh": "{0} 必须在 {1} 到 {2} 之间。"
  },
  {
   "en": "{0} must be between {1} and {2}.",
   "es": "{0} debe estar entre {1} y {2}.",
   "ja": "{0} は {1} から {2} の範囲である必要があります。",
   "ko": "{0} 은(는) {1}~{2} 사이여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)\\~(.+?)\\ 사이여야\\ 합니다\\.$",
   "zh": "{0} 必须在 {1} 到 {2} 之间。"
  },
  {
   "en": "{0} must not exceed {1} items.",
   "es": "{0} no puede superar los {1} elementos.",
   "ja": "{0} は {1} 件を超えることはできません。",
   "ko": "{0} 은(는) {1}개를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能超过 {1} 项。"
  },
  {
   "en": "{0} must not exceed {1} items.",
   "es": "{0} no puede superar los {1} elementos.",
   "ja": "{0} は {1} 件を超えることはできません。",
   "ko": "{0} 은(는) {1}건을 넘을 수 없습니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)건을\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能超过 {1} 项。"
  },
  {
   "en": "{0} must not exceed {1} characters.",
   "es": "{0} no puede superar los {1} caracteres.",
   "ja": "{0} は {1} 文字を超えることはできません。",
   "ko": "{0} 은(는) {1}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能超过 {1} 个字符。"
  },
  {
   "en": "{0} must be an object.",
   "es": "{0} debe ser un objeto.",
   "ja": "{0} はオブジェクトである必要があります。",
   "ko": "{0} 은(는) 객체여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 객체여야\\ 합니다\\.$",
   "zh": "{0} 必须是对象。"
  },
  {
   "en": "{0} must be a string.",
   "es": "{0} debe ser una cadena de texto.",
   "ja": "{0} は文字列である必要があります。",
   "ko": "{0} 은(는) 문자열이어야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 必须是字符串。"
  },
  {
   "en": "{0} must be a boolean.",
   "es": "{0} debe ser un booleano.",
   "ja": "{0} は真偽値である必要があります。",
   "ko": "{0} 은(는) 불리언이어야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 불리언이어야\\ 합니다\\.$",
   "zh": "{0} 必须是布尔值。"
  },
  {
   "en": "{0} cannot be empty.",
   "es": "{0} no puede estar vacío.",
   "ja": "{0} は空にできません。",
   "ko": "{0} 은(는) 비울 수 없습니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 비울\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能为空。"
  },
  {
   "en": "{0} cannot be modified.",
   "es": "{0} no se puede modificar.",
   "ja": "{0} は修正できません。",
   "ko": "{0} 은(는) 수정할 수 없습니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 수정할\\ 수\\ 없습니다\\.$",
   "zh": "{0} 不能修改。"
  },
  {
   "en": "{0} must be a number.",
   "es": "{0} debe ser un número.",
   "ja": "{0} は数値である必要があります。",
   "ko": "{0} 은(는) 숫자여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 숫자여야\\ 합니다\\.$",
   "zh": "{0} 必须是数字。"
  },
  {
   "en": "{0} must be a finite number.",
   "es": "{0} debe ser un número finito.",
   "ja": "{0} は有限の数値である必要があります。",
   "ko": "{0} 은(는) 유한한 숫자여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 유한한\\ 숫자여야\\ 합니다\\.$",
   "zh": "{0} 必须是有限数字。"
  },
  {
   "en": "{0} cannot be modified through this endpoint. Use PUT /tool-catalogs/{{catalogId}}/schema.",
   "es": "{0} no se puede modificar mediante este endpoint. Utilice PUT /tool-catalogs/{{catalogId}}/schema.",
   "ja": "{0} はこのエンドポイントでは修正できません。PUT /tool-catalogs/{{catalogId}}/schema を使用してください。",
   "ko": "{0} 은(는) 이 엔드포인트로 수정할 수 없습니다. PUT /tool-catalogs/{{catalogId}}/schema 를 사용하세요.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 이\\ 엔드포인트로\\ 수정할\\ 수\\ 없습니다\\.\\ PUT\\ /tool\\-catalogs/\\{catalogId\\}/schema\\ 를\\ 사용하세요\\.$",
   "zh": "{0} 不能通过此端点修改。请使用 PUT /tool-catalogs/{{catalogId}}/schema。"
  },
  {
   "en": "{0} must be an integer (the canonical column is INT).",
   "es": "{0} debe ser un entero (la columna canónica es INT).",
   "ja": "{0} は整数である必要があります(正本カラムが INT)。",
   "ko": "{0} 은(는) 정수여야 합니다(정본 컬럼이 INT).",
   "re": "^(.+?)\\ 은\\(는\\)\\ 정수여야\\ 합니다\\(정본\\ 컬럼이\\ INT\\)\\.$",
   "zh": "{0} 必须是整数(标准列为 INT)。"
  },
  {
   "en": "{0} must be an integer.",
   "es": "{0} debe ser un entero.",
   "ja": "{0} は整数である必要があります。",
   "ko": "{0} 은(는) 정수여야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 정수여야\\ 합니다\\.$",
   "zh": "{0} 必须是整数。"
  },
  {
   "en": "{0} must be an integer or null.",
   "es": "{0} debe ser un entero o null.",
   "ja": "{0} は整数または null である必要があります。",
   "ko": "{0} 은(는) 정수이거나 null 이어야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 정수이거나\\ null\\ 이어야\\ 합니다\\.$",
   "zh": "{0} 必须是整数或 null。"
  },
  {
   "en": "{0} must be an array of at most {1} items.",
   "es": "{0} debe ser un arreglo de como máximo {1} elementos.",
   "ja": "{0} は最大 {1} 件の配列である必要があります。",
   "ko": "{0} 은(는) 최대 {1}개의 배열이어야 합니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "{0} 必须是最多包含 {1} 项的数组。"
  },
  {
   "en": "{0} must not exceed {1} keys.",
   "es": "{0} no puede superar las {1} claves.",
   "ja": "{0} はキー {1} 個を超えることはできません。",
   "ko": "{0} 은(는) 키 {1}개를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 은\\(는\\)\\ 키\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 的键不能超过 {1} 个。"
  },
  {
   "en": "{0} cannot be read as text.",
   "es": "{0} no se puede leer como texto.",
   "ja": "{0} をテキストとして読み取れません。",
   "ko": "{0} 을(를) 텍스트로 읽을 수 없습니다.",
   "re": "^(.+?)\\ 을\\(를\\)\\ 텍스트로\\ 읽을\\ 수\\ 없습니다\\.$",
   "zh": "无法将 {0} 作为文本读取。"
  },
  {
   "en": "The response from {0} cannot be parsed.",
   "es": "No se puede interpretar la respuesta de {0}.",
   "ja": "{0} の応答を解釈できません。",
   "ko": "{0} 응답을 해석할 수 없습니다.",
   "re": "^(.+?)\\ 응답을\\ 해석할\\ 수\\ 없습니다\\.$",
   "zh": "无法解析 {0} 的响应。"
  },
  {
   "en": "{1} of {0} must be one of {2}.",
   "es": "{1} de {0} debe ser uno de {2}.",
   "ja": "{0} の {1} は {2} のいずれかである必要があります。",
   "ko": "{0} 의 {1} 는 {2} 중 하나여야 합니다.",
   "re": "^(.+?)\\ 의\\ (.+?)\\ 는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "{0} 的 {1} 必须是 {2} 之一。"
  },
  {
   "en": "{1} of {0} must not exceed {2} characters.",
   "es": "{1} de {0} no puede superar los {2} caracteres.",
   "ja": "{0} の {1} は {2} 文字を超えることはできません。",
   "ko": "{0} 의 {1} 는 {2}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 의\\ (.+?)\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 的 {1} 不能超过 {2} 个字符。"
  },
  {
   "en": "{1} of {0} must be a string.",
   "es": "{1} de {0} debe ser una cadena de texto.",
   "ja": "{0} の {1} は文字列である必要があります。",
   "ko": "{0} 의 {1} 는 문자열이어야 합니다.",
   "re": "^(.+?)\\ 의\\ (.+?)\\ 는\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 的 {1} 必须是字符串。"
  },
  {
   "en": "{1} of {0} must be a non-empty string.",
   "es": "{1} de {0} debe ser una cadena de texto no vacía.",
   "ja": "{0} の {1} は空でない文字列である必要があります。",
   "ko": "{0} 의 {1} 는 비어 있지 않은 문자열이어야 합니다.",
   "re": "^(.+?)\\ 의\\ (.+?)\\ 는\\ 비어\\ 있지\\ 않은\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 的 {1} 必须是非空字符串。"
  },
  {
   "en": "{1} of {0} must be a number.",
   "es": "{1} de {0} debe ser un número.",
   "ja": "{0} の {1} は数値である必要があります。",
   "ko": "{0} 의 {1} 는 숫자여야 합니다.",
   "re": "^(.+?)\\ 의\\ (.+?)\\ 는\\ 숫자여야\\ 합니다\\.$",
   "zh": "{0} 的 {1} 必须是数字。"
  },
  {
   "en": "Each item in {0} must not exceed {1} characters.",
   "es": "Cada elemento de {0} no puede superar los {1} caracteres.",
   "ja": "{0} の各項目は {1} 文字を超えることはできません。",
   "ko": "{0} 의 각 항목은 {1}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 의\\ 각\\ 항목은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 的每一项都不能超过 {1} 个字符。"
  },
  {
   "en": "Each item in {0} must be an object.",
   "es": "Cada elemento de {0} debe ser un objeto.",
   "ja": "{0} の各項目はオブジェクトである必要があります。",
   "ko": "{0} 의 각 항목은 객체여야 합니다.",
   "re": "^(.+?)\\ 의\\ 각\\ 항목은\\ 객체여야\\ 합니다\\.$",
   "zh": "{0} 的每一项都必须是对象。"
  },
  {
   "en": "Each item in {0} must be a string.",
   "es": "Cada elemento de {0} debe ser una cadena de texto.",
   "ja": "{0} の各項目は文字列である必要があります。",
   "ko": "{0} 의 각 항목은 문자열이어야 합니다.",
   "re": "^(.+?)\\ 의\\ 각\\ 항목은\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 的每一项都必须是字符串。"
  },
  {
   "en": "Items in {0} cannot be empty.",
   "es": "Los elementos de {0} no pueden estar vacíos.",
   "ja": "{0} の項目を空にすることはできません。",
   "ko": "{0} 의 각 항목은 비어 있을 수 없습니다.",
   "re": "^(.+?)\\ 의\\ 각\\ 항목은\\ 비어\\ 있을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 的项不能为空。"
  },
  {
   "en": "Each item in {0} must be a non-empty string.",
   "es": "Cada elemento de {0} debe ser una cadena de texto no vacía.",
   "ja": "{0} の各項目は空でない文字列である必要があります。",
   "ko": "{0} 의 각 항목은 비어 있지 않은 문자열이어야 합니다.",
   "re": "^(.+?)\\ 의\\ 각\\ 항목은\\ 비어\\ 있지\\ 않은\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 的每一项都必须是非空字符串。"
  },
  {
   "en": "The entry point {1} of {0} must be exactly this agent's key '{2}' (found: {3}).",
   "es": "El punto de entrada {1} de {0} debe ser únicamente la clave '{2}' de este agente (existentes: {3}).",
   "ja": "{0} のエントリポイント {1} は、このエージェントのキー '{2}' 1 つである必要があります(現在: {3})。",
   "ko": "{0} 의 진입점 {1} 은 이 에이전트의 key '{2}' 하나여야 합니다(있는 것: {3}).",
   "re": "^(.+?)\\ 의\\ 진입점\\ (.+?)\\ 은\\ 이\\ 에이전트의\\ key\\ '(.+?)'\\ 하나여야\\ 합니다\\(있는\\ 것:\\ (.+?)\\)\\.$",
   "zh": "{0} 的入口点 {1} 必须是此智能体的键 '{2}' 且仅此一个(现有:{3})。"
  },
  {
   "en": "Keys of {0} must be 1 to {1} characters.",
   "es": "Las claves de {0} deben tener de 1 a {1} caracteres.",
   "ja": "{0} のキーは 1~{1} 文字である必要があります。",
   "ko": "{0} 의 키는 1~{1}자여야 합니다.",
   "re": "^(.+?)\\ 의\\ 키는\\ 1\\~(.+?)자여야\\ 합니다\\.$",
   "zh": "{0} 的键必须为 1~{1} 个字符。"
  },
  {
   "en": "Each item in {0} must not exceed {1} characters.",
   "es": "Cada elemento de {0} no puede superar los {1} caracteres.",
   "ja": "{0} の各項目は {1} 文字を超えることはできません。",
   "ko": "{0} 의 항목은 {1}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 의\\ 항목은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 的每一项都不能超过 {1} 个字符。"
  },
  {
   "en": "Each item in {0} must be an object.",
   "es": "Cada elemento de {0} debe ser un objeto.",
   "ja": "{0} の各項目はオブジェクトである必要があります。",
   "ko": "{0} 의 항목은 객체여야 합니다.",
   "re": "^(.+?)\\ 의\\ 항목은\\ 객체여야\\ 합니다\\.$",
   "zh": "{0} 的每一项都必须是对象。"
  },
  {
   "en": "Items in {0} cannot be empty.",
   "es": "Los elementos de {0} no pueden estar vacíos.",
   "ja": "{0} の項目を空にすることはできません。",
   "ko": "{0} 의 항목은 비어 있을 수 없습니다.",
   "re": "^(.+?)\\ 의\\ 항목은\\ 비어\\ 있을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 的项不能为空。"
  },
  {
   "en": "Each item in {0} must be a non-empty string.",
   "es": "Cada elemento de {0} debe ser una cadena de texto no vacía.",
   "ja": "{0} の各項目は空でない文字列である必要があります。",
   "ko": "{0} 의 항목은 비어 있지 않은 문자열이어야 합니다.",
   "re": "^(.+?)\\ 의\\ 항목은\\ 비어\\ 있지\\ 않은\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 的每一项都必须是非空字符串。"
  },
  {
   "en": "{0} is not JSON.",
   "es": "{0} no es JSON.",
   "ja": "{0} は JSON ではありません。",
   "ko": "{0} 이(가) JSON 이 아닙니다.",
   "re": "^(.+?)\\ 이\\(가\\)\\ JSON\\ 이\\ 아닙니다\\.$",
   "zh": "{0} 不是 JSON。"
  },
  {
   "en": "{0} is too long ({1} characters).",
   "es": "{0} es demasiado largo ({1} caracteres).",
   "ja": "{0} が長すぎます({1} 文字)。",
   "ko": "{0} 이(가) 너무 깁니다({1}자).",
   "re": "^(.+?)\\ 이\\(가\\)\\ 너무\\ 깁니다\\((.+?)자\\)\\.$",
   "zh": "{0} 过长({1} 个字符)。"
  },
  {
   "en": "{0} is required.",
   "es": "{0} es obligatorio.",
   "ja": "{0} は必須です。",
   "ko": "{0} 이(가) 필요합니다.",
   "re": "^(.+?)\\ 이\\(가\\)\\ 필요합니다\\.$",
   "zh": "{0} 为必填项。"
  },
  {
   "en": "Target role number {1} of the {0} strategy must be '{2}'.",
   "es": "El rol de destino n.º {1} de la estrategia {0} debe ser '{2}'.",
   "ja": "{0} 戦略の {1} 番目の対象ロールは '{2}' である必要があります。",
   "ko": "{0} 전략의 {1}번째 대상 역할은 '{2}' 여야 합니다.",
   "re": "^(.+?)\\ 전략의\\ (.+?)번째\\ 대상\\ 역할은\\ '(.+?)'\\ 여야\\ 합니다\\.$",
   "zh": "{0} 策略的第 {1} 个目标角色必须是 '{2}'。"
  },
  {
   "en": "The weights of the {0} strategy must sum to {1} (currently {2}).",
   "es": "La suma de los pesos de la estrategia {0} debe ser {1} (actualmente {2}).",
   "ja": "{0} 戦略の重みの合計は {1} である必要があります(現在 {2})。",
   "ko": "{0} 전략의 가중치 합은 {1} 이어야 합니다(현재 {2}).",
   "re": "^(.+?)\\ 전략의\\ 가중치\\ 합은\\ (.+?)\\ 이어야\\ 합니다\\(현재\\ (.+?)\\)\\.$",
   "zh": "{0} 策略的权重总和必须为 {1}(当前为 {2})。"
  },
  {
   "en": "The total length of {0} must not exceed {1} bytes.",
   "es": "La longitud total de {0} no puede superar los {1} bytes.",
   "ja": "{0} 全体の長さは {1} バイトを超えることはできません。",
   "ko": "{0} 전체 길이가 {1} 바이트를 넘을 수 없습니다.",
   "re": "^(.+?)\\ 전체\\ 길이가\\ (.+?)\\ 바이트를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 的总长度不能超过 {1} 字节。"
  },
  {
   "en": "{0} total cost: {1} (resources {2} · tokens {3}). The overall statistics PDF is attached.",
   "es": "Costo total de {0}: {1} (recursos {2} · tokens {3}). Se adjunta el PDF de estadísticas generales.",
   "ja": "{0} の総費用 {1}(リソース {2} · トークン {3})。全体統計の PDF を添付しました。",
   "ko": "{0} 전체 비용 {1} (자원 {2} · 토큰 {3}). 전체 통계 PDF 를 첨부했습니다.",
   "re": "^(.+?)\\ 전체\\ 비용\\ (.+?)\\ \\(자원\\ (.+?)\\ ·\\ 토큰\\ (.+?)\\)\\.\\ 전체\\ 통계\\ PDF\\ 를\\ 첨부했습니다\\.$",
   "zh": "{0} 总费用 {1}(资源 {2} · token {3})。已附上整体统计 PDF。"
  },
  {
   "en": "Failed to retrieve {0} ({1})",
   "es": "Error al consultar {0} ({1})",
   "ja": "{0} の取得に失敗しました({1})",
   "ko": "{0} 조회 실패({1})",
   "re": "^(.+?)\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询 {0} 失败({1})"
  },
  {
   "en": "Failed to retrieve {0}: {1}",
   "es": "Error al consultar {0}: {1}",
   "ja": "{0} の取得に失敗しました: {1}",
   "ko": "{0} 조회 실패: {1}",
   "re": "^(.+?)\\ 조회\\ 실패:\\ (.+?)$",
   "zh": "查询 {0} 失败:{1}"
  },
  {
   "en": "The {0} type does not support synthetic batches.",
   "es": "El tipo {0} no admite lotes sintéticos.",
   "ja": "{0} 種別は合成バッチをサポートしていません。",
   "ko": "{0} 종류는 합성 배치를 지원하지 않습니다.",
   "re": "^(.+?)\\ 종류는\\ 합성\\ 배치를\\ 지원하지\\ 않습니다\\.$",
   "zh": "{0} 类型不支持合成批处理。"
  },
  {
   "en": "The {0} address is not configured.",
   "es": "La dirección de {0} no está configurada.",
   "ja": "{0} のアドレスが設定されていません。",
   "ko": "{0} 주소가 설정되지 않았습니다.",
   "re": "^(.+?)\\ 주소가\\ 설정되지\\ 않았습니다\\.$",
   "zh": "未设置 {0} 地址。"
  },
  {
   "en": "Tool definitions in the {0} catalog cannot be converted to a schema.",
   "es": "Las definiciones de herramientas del catálogo {0} no se pueden convertir en un esquema.",
   "ja": "{0} カタログのツール定義はスキーマに変更できません。",
   "ko": "{0} 카탈로그의 도구 정의는 스키마로 바꿀 수 없습니다.",
   "re": "^(.+?)\\ 카탈로그의\\ 도구\\ 정의는\\ 스키마로\\ 바꿀\\ 수\\ 없습니다\\.$",
   "zh": "{0} 目录的工具定义无法转换为架构。"
  },
  {
   "en": "The {0} column name is invalid.",
   "es": "El nombre de columna {0} no es válido.",
   "ja": "{0} カラム名が正しくありません。",
   "ko": "{0} 컬럼 이름이 올바르지 않습니다.",
   "re": "^(.+?)\\ 컬럼\\ 이름이\\ 올바르지\\ 않습니다\\.$",
   "zh": "{0} 列名无效。"
  },
  {
   "en": "The {0} query parameter is required.",
   "es": "Se requiere el parámetro de consulta {0}.",
   "ja": "{0} クエリパラメーターが必要です。",
   "ko": "{0} 쿼리 파라미터가 필요합니다.",
   "re": "^(.+?)\\ 쿼리\\ 파라미터가\\ 필요합니다\\.$",
   "zh": "需要 {0} 查询参数。"
  },
  {
   "en": "The value of the {0} parameter is outside the allowed range.",
   "es": "El valor del parámetro {0} está fuera del rango permitido.",
   "ja": "{0} パラメーターの値が許容範囲を超えています。",
   "ko": "{0} 파라미터 값이 허용 범위를 벗어났습니다.",
   "re": "^(.+?)\\ 파라미터\\ 값이\\ 허용\\ 범위를\\ 벗어났습니다\\.$",
   "zh": "{0} 参数的值超出允许范围。"
  },
  {
   "en": "The {0} parameter must be an integer.",
   "es": "El parámetro {0} debe ser un entero.",
   "ja": "{0} パラメーターは整数である必要があります。",
   "ko": "{0} 파라미터는 정수여야 합니다.",
   "re": "^(.+?)\\ 파라미터는\\ 정수여야\\ 합니다\\.$",
   "zh": "{0} 参数必须是整数。"
  },
  {
   "en": "The {0} parameter is required.",
   "es": "El parámetro {0} es obligatorio.",
   "ja": "{0} パラメーターは必須です。",
   "ko": "{0} 파라미터는 필수입니다.",
   "re": "^(.+?)\\ 파라미터는\\ 필수입니다\\.$",
   "zh": "{0} 参数为必填项。"
  },
  {
   "en": "The {0} field must be an ISO 8601 date-time.",
   "es": "El campo {0} debe ser una fecha y hora ISO 8601.",
   "ja": "{0} フィールド は ISO 8601 形式の日時である必要があります。",
   "ko": "{0} 필드는 ISO 8601 date-time 이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ ISO\\ 8601\\ date\\-time\\ 이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是 ISO 8601 日期时间。"
  },
  {
   "en": "The {0} field must be a string.",
   "es": "El campo {0} debe ser una cadena de texto.",
   "ja": "{0} フィールド は文字列である必要があります。",
   "ko": "{0} 필드는 ISO-8601 문자열이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ ISO\\-8601\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是字符串。"
  },
  {
   "en": "The {0} field must be a boolean.",
   "es": "El campo {0} debe ser un booleano.",
   "ja": "{0} フィールド は真偽値である必要があります。",
   "ko": "{0} 필드는 boolean 이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ boolean\\ 이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是布尔值。"
  },
  {
   "en": "The {0} field must be a string.",
   "es": "El campo {0} debe ser una cadena de texto.",
   "ja": "{0} フィールド は文字列である必要があります。",
   "ko": "{0} 필드는 date-time 문자열이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ date\\-time\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是字符串。"
  },
  {
   "en": "The {0} field cannot be null.",
   "es": "El campo {0} no puede ser null.",
   "ja": "{0} フィールド を null にすることはできません。",
   "ko": "{0} 필드는 null 일 수 없습니다.",
   "re": "^(.+?)\\ 필드는\\ null\\ 일\\ 수\\ 없습니다\\.$",
   "zh": "{0} 字段 不能为 null。"
  },
  {
   "en": "The {0} field must be true or false.",
   "es": "El campo {0} debe ser true o false.",
   "ja": "{0} フィールド は true または false である必要があります。",
   "ko": "{0} 필드는 true/false 여야 합니다.",
   "re": "^(.+?)\\ 필드는\\ true/false\\ 여야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是 true 或 false。"
  },
  {
   "en": "The {0} field must be an object.",
   "es": "El campo {0} debe ser un objeto.",
   "ja": "{0} フィールド はオブジェクトである必要があります。",
   "ko": "{0} 필드는 객체여야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 객체여야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是对象。"
  },
  {
   "en": "The {0} field must be an array of strings.",
   "es": "El campo {0} debe ser un arreglo de cadenas de texto.",
   "ja": "{0} フィールド は文字列の配列である必要があります。",
   "ko": "{0} 필드는 문자열 배열이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 문자열\\ 배열이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是字符串数组。"
  },
  {
   "en": "The {0} field must be a string or null.",
   "es": "El campo {0} debe ser una cadena de texto o null.",
   "ja": "{0} フィールド は文字列または null である必要があります。",
   "ko": "{0} 필드는 문자열이거나 null 이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 문자열이거나\\ null\\ 이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是字符串或 null。"
  },
  {
   "en": "The {0} field must be a string.",
   "es": "El campo {0} debe ser una cadena de texto.",
   "ja": "{0} フィールド は文字列である必要があります。",
   "ko": "{0} 필드는 문자열이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是字符串。"
  },
  {
   "en": "The {0} field must be an array.",
   "es": "El campo {0} debe ser un arreglo.",
   "ja": "{0} フィールド は配列である必要があります。",
   "ko": "{0} 필드는 배열이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 배열이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是数组。"
  },
  {
   "en": "The {0} field must be a boolean.",
   "es": "El campo {0} debe ser un booleano.",
   "ja": "{0} フィールド は真偽値である必要があります。",
   "ko": "{0} 필드는 불리언이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 불리언이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是布尔值。"
  },
  {
   "en": "The {0} field cannot be empty.",
   "es": "El campo {0} no puede estar vacío.",
   "ja": "{0} フィールド は空にできません。",
   "ko": "{0} 필드는 비어 있을 수 없습니다.",
   "re": "^(.+?)\\ 필드는\\ 비어\\ 있을\\ 수\\ 없습니다\\.$",
   "zh": "{0} 字段 不能为空。"
  },
  {
   "en": "The {0} field is managed by the server and cannot be modified.",
   "es": "El campo {0} lo administra el servidor y no se puede modificar.",
   "ja": "{0} フィールドはサーバーが管理するため修正できません。",
   "ko": "{0} 필드는 서버가 관리하므로 수정할 수 없습니다.",
   "re": "^(.+?)\\ 필드는\\ 서버가\\ 관리하므로\\ 수정할\\ 수\\ 없습니다\\.$",
   "zh": "{0} 字段由服务器管理,不能修改。"
  },
  {
   "en": "The {0} field is managed by the server and cannot be modified through this endpoint.",
   "es": "El campo {0} lo administra el servidor y no se puede modificar mediante este endpoint.",
   "ja": "{0} フィールドはサーバーが管理するため、このエンドポイントでは修正できません。",
   "ko": "{0} 필드는 서버가 관리하므로 이 엔드포인트로 수정할 수 없습니다.",
   "re": "^(.+?)\\ 필드는\\ 서버가\\ 관리하므로\\ 이\\ 엔드포인트로\\ 수정할\\ 수\\ 없습니다\\.$",
   "zh": "{0} 字段由服务器管理,不能通过此端点修改。"
  },
  {
   "en": "The {0} field must be a number.",
   "es": "El campo {0} debe ser un número.",
   "ja": "{0} フィールド は数値である必要があります。",
   "ko": "{0} 필드는 숫자여야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 숫자여야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是数字。"
  },
  {
   "en": "The {0} field must be a finite number.",
   "es": "El campo {0} debe ser un número finito.",
   "ja": "{0} フィールド は有限の数値である必要があります。",
   "ko": "{0} 필드는 유한한 숫자여야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 유한한\\ 숫자여야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是有限数字。"
  },
  {
   "en": "The {0} field must be an integer.",
   "es": "El campo {0} debe ser un entero.",
   "ja": "{0} フィールド は整数である必要があります。",
   "ko": "{0} 필드는 정수여야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 정수여야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是整数。"
  },
  {
   "en": "The {0} field must be an array of at most {1} items.",
   "es": "El campo {0} debe ser un arreglo de como máximo {1} elementos.",
   "ja": "{0} フィールド は最大 {1} 件の配列である必要があります。",
   "ko": "{0} 필드는 최대 {1}개의 배열이어야 합니다.",
   "re": "^(.+?)\\ 필드는\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "{0} 字段 必须是最多包含 {1} 项的数组。"
  },
  {
   "en": "The {0} field is required.",
   "es": "El campo {0} es obligatorio.",
   "ja": "{0} フィールド は必須です。",
   "ko": "{0} 필드는 필수입니다.",
   "re": "^(.+?)\\ 필드는\\ 필수입니다\\.$",
   "zh": "{0} 字段 为必填项。"
  },
  {
   "en": "Items in {0} must be strings of 1 to {1} characters.",
   "es": "Los elementos de {0} deben ser cadenas de texto de 1 a {1} caracteres.",
   "ja": "{0} の項目は 1~{1} 文字の文字列である必要があります。",
   "ko": "{0} 항목은 1~{1}자 문자열이어야 합니다.",
   "re": "^(.+?)\\ 항목은\\ 1\\~(.+?)자\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 的项必须是 1~{1} 个字符的字符串。"
  },
  {
   "en": "Each item in {0} must be one of {1}.",
   "es": "Cada elemento de {0} debe ser uno de {1}.",
   "ja": "{0} の各項目は {1} のいずれかである必要があります。",
   "ko": "{0} 항목은 {1} 중 하나여야 합니다.",
   "re": "^(.+?)\\ 항목은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "{0} 的每一项都必须是 {1} 之一。"
  },
  {
   "en": "Each item in {0} must be an object.",
   "es": "Cada elemento de {0} debe ser un objeto.",
   "ja": "{0} の各項目はオブジェクトである必要があります。",
   "ko": "{0} 항목은 객체여야 합니다.",
   "re": "^(.+?)\\ 항목은\\ 객체여야\\ 합니다\\.$",
   "zh": "{0} 的每一项都必须是对象。"
  },
  {
   "en": "The key of each {0} item must be a string of 1 to {1} characters.",
   "es": "La clave (key) de cada elemento de {0} debe ser una cadena de texto de 1 a {1} caracteres.",
   "ja": "{0} 項目の key は 1~{1} 文字の文字列である必要があります。",
   "ko": "{0} 항목의 key 는 1~{1}자 문자열이어야 합니다.",
   "re": "^(.+?)\\ 항목의\\ key\\ 는\\ 1\\~(.+?)자\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 项的 key 必须是 1~{1} 个字符的字符串。"
  },
  {
   "en": "The value of each {0} item must be a string of {1} characters or fewer.",
   "es": "El valor (value) de cada elemento de {0} debe ser una cadena de texto de {1} caracteres o menos.",
   "ja": "{0} 項目の value は {1} 文字以下の文字列である必要があります。",
   "ko": "{0} 항목의 value 는 {1}자 이하 문자열이어야 합니다.",
   "re": "^(.+?)\\ 항목의\\ value\\ 는\\ (.+?)자\\ 이하\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0} 项的 value 必须是不超过 {1} 个字符的字符串。"
  },
  {
   "en": "A valid agent API key is required in the {0} header.",
   "es": "Se requiere una clave de API de agente válida en el encabezado {0}.",
   "ja": "{0} ヘッダーに有効なエージェント API キーが必要です。",
   "ko": "{0} 헤더에 유효한 에이전트 API 키가 필요합니다.",
   "re": "^(.+?)\\ 헤더에\\ 유효한\\ 에이전트\\ API\\ 키가\\ 필요합니다\\.$",
   "zh": "{0} 请求头中需要有效的智能体 API 密钥。"
  },
  {
   "en": "This agent's API key is required in the {0} header.",
   "es": "Se requiere la clave de API de este agente en el encabezado {0}.",
   "ja": "{0} ヘッダーにこのエージェントの API キーが必要です。",
   "ko": "{0} 헤더에 이 에이전트의 API 키가 필요합니다.",
   "re": "^(.+?)\\ 헤더에\\ 이\\ 에이전트의\\ API\\ 키가\\ 필요합니다\\.$",
   "zh": "{0} 请求头中需要此智能体的 API 密钥。"
  },
  {
   "en": "The {0} call failed with {1}.",
   "es": "La llamada a {0} falló con {1}.",
   "ja": "{0} の呼び出しが {1} で失敗しました。",
   "ko": "{0} 호출이 {1} 로 실패했습니다.",
   "re": "^(.+?)\\ 호출이\\ (.+?)\\ 로\\ 실패했습니다\\.$",
   "zh": "{0} 调用因 {1} 失败。"
  },
  {
   "en": "{0}.delegateUserId must not exceed {1} characters.",
   "es": "{0}.delegateUserId no puede superar los {1} caracteres.",
   "ja": "{0}.delegateUserId は {1} 文字を超えることはできません。",
   "ko": "{0}.delegateUserId 는 {1}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\.delegateUserId\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0}.delegateUserId 不能超过 {1} 个字符。"
  },
  {
   "en": "The {0}.delegateUserId field must be a string or null.",
   "es": "El campo {0}.delegateUserId debe ser una cadena de texto o null.",
   "ja": "{0}.delegateUserId フィールド は文字列または null である必要があります。",
   "ko": "{0}.delegateUserId 필드는 문자열이거나 null 이어야 합니다.",
   "re": "^(.+?)\\.delegateUserId\\ 필드는\\ 문자열이거나\\ null\\ 이어야\\ 합니다\\.$",
   "zh": "{0}.delegateUserId 字段 必须是字符串或 null。"
  },
  {
   "en": "The {0}.extraApproverIds field must be an array of at most {1} items.",
   "es": "El campo {0}.extraApproverIds debe ser un arreglo de como máximo {1} elementos.",
   "ja": "{0}.extraApproverIds フィールド は最大 {1} 件の配列である必要があります。",
   "ko": "{0}.extraApproverIds 필드는 최대 {1}개의 배열이어야 합니다.",
   "re": "^(.+?)\\.extraApproverIds\\ 필드는\\ 최대\\ (.+?)개의\\ 배열이어야\\ 합니다\\.$",
   "zh": "{0}.extraApproverIds 字段 必须是最多包含 {1} 项的数组。"
  },
  {
   "en": "Items in {0}.extraApproverIds must be strings of 1 to {1} characters.",
   "es": "Los elementos de {0}.extraApproverIds deben ser cadenas de texto de 1 a {1} caracteres.",
   "ja": "{0}.extraApproverIds の項目は 1~{1} 文字の文字列である必要があります。",
   "ko": "{0}.extraApproverIds 항목은 1~{1}자 문자열이어야 합니다.",
   "re": "^(.+?)\\.extraApproverIds\\ 항목은\\ 1\\~(.+?)자\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0}.extraApproverIds 的项必须是 1~{1} 个字符的字符串。"
  },
  {
   "en": "{0}.gpu must be an integer from 0 to 16.",
   "es": "{0}.gpu debe ser un entero de 0 a 16.",
   "ja": "{0}.gpu は 0~16 の整数である必要があります。",
   "ko": "{0}.gpu 는 0~16 정수여야 합니다.",
   "re": "^(.+?)\\.gpu\\ 는\\ 0\\~16\\ 정수여야\\ 합니다\\.$",
   "zh": "{0}.gpu 必须是 0~16 的整数。"
  },
  {
   "en": "{0}.imageId is invalid.",
   "es": "{0}.imageId no es válido.",
   "ja": "{0}.imageId が正しくありません。",
   "ko": "{0}.imageId 가 올바르지 않습니다.",
   "re": "^(.+?)\\.imageId\\ 가\\ 올바르지\\ 않습니다\\.$",
   "zh": "{0}.imageId 无效。"
  },
  {
   "en": "{0}.maxNullRatio must be between 0 and 1.",
   "es": "{0}.maxNullRatio debe estar entre 0 y 1.",
   "ja": "{0}.maxNullRatio は 0~1 である必要があります。",
   "ko": "{0}.maxNullRatio 는 0~1 이어야 합니다.",
   "re": "^(.+?)\\.maxNullRatio\\ 는\\ 0\\~1\\ 이어야\\ 합니다\\.$",
   "zh": "{0}.maxNullRatio 必须在 0~1 之间。"
  },
  {
   "en": "Each item in {0}.notifyChannels must be one of {1}.",
   "es": "Cada elemento de {0}.notifyChannels debe ser uno de {1}.",
   "ja": "{0}.notifyChannels の各項目は {1} のいずれかである必要があります。",
   "ko": "{0}.notifyChannels 의 항목은 {1} 중 하나여야 합니다.",
   "re": "^(.+?)\\.notifyChannels\\ 의\\ 항목은\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "{0}.notifyChannels 的每一项都必须是 {1} 之一。"
  },
  {
   "en": "The {0}.notifyChannels field must be an array.",
   "es": "El campo {0}.notifyChannels debe ser un arreglo.",
   "ja": "{0}.notifyChannels フィールド は配列である必要があります。",
   "ko": "{0}.notifyChannels 필드는 배열이어야 합니다.",
   "re": "^(.+?)\\.notifyChannels\\ 필드는\\ 배열이어야\\ 합니다\\.$",
   "zh": "{0}.notifyChannels 字段 必须是数组。"
  },
  {
   "en": "The {0}.notifyOnComplete field must be a boolean.",
   "es": "El campo {0}.notifyOnComplete debe ser un booleano.",
   "ja": "{0}.notifyOnComplete フィールド は真偽値である必要があります。",
   "ko": "{0}.notifyOnComplete 필드는 불리언이어야 합니다.",
   "re": "^(.+?)\\.notifyOnComplete\\ 필드는\\ 불리언이어야\\ 합니다\\.$",
   "zh": "{0}.notifyOnComplete 字段 必须是布尔值。"
  },
  {
   "en": "The {0}.notifyOnComplete field is required.",
   "es": "El campo {0}.notifyOnComplete es obligatorio.",
   "ja": "{0}.notifyOnComplete フィールド は必須です。",
   "ko": "{0}.notifyOnComplete 필드는 필수입니다.",
   "re": "^(.+?)\\.notifyOnComplete\\ 필드는\\ 필수입니다\\.$",
   "zh": "{0}.notifyOnComplete 字段 为必填项。"
  },
  {
   "en": "If {0}.resourceSource is catalog, catalogItemId is required.",
   "es": "Si {0}.resourceSource es catalog, se requiere catalogItemId.",
   "ja": "{0}.resourceSource が catalog の場合、catalogItemId が必要です。",
   "ko": "{0}.resourceSource 가 catalog 이면 catalogItemId 가 필요합니다.",
   "re": "^(.+?)\\.resourceSource\\ 가\\ catalog\\ 이면\\ catalogItemId\\ 가\\ 필요합니다\\.$",
   "zh": "当 {0}.resourceSource 为 catalog 时,需要 catalogItemId。"
  },
  {
   "en": "{0}.resourceSource must be either catalog or manual.",
   "es": "{0}.resourceSource debe ser catalog o manual.",
   "ja": "{0}.resourceSource は catalog | manual のいずれかである必要があります。",
   "ko": "{0}.resourceSource 는 catalog | manual 중 하나여야 합니다.",
   "re": "^(.+?)\\.resourceSource\\ 는\\ catalog\\ \\|\\ manual\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "{0}.resourceSource 必须是 catalog | manual 之一。"
  },
  {
   "en": "{0}.{1} must not exceed {2} characters.",
   "es": "{0}.{1} no puede superar los {2} caracteres.",
   "ja": "{0}.{1} は {2} 文字を超えることはできません。",
   "ko": "{0}.{1} 값은 {2}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\.(.+?)\\ 값은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0}.{1} 不能超过 {2} 个字符。"
  },
  {
   "en": "{0}.{1} must be a string.",
   "es": "{0}.{1} debe ser una cadena de texto.",
   "ja": "{0}.{1} は文字列である必要があります。",
   "ko": "{0}.{1} 값은 문자열이어야 합니다.",
   "re": "^(.+?)\\.(.+?)\\ 값은\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0}.{1} 必须是字符串。"
  },
  {
   "en": "{0}.{1} must be in k8s quantity format (e.g. 500m, 2, 512Mi, 4Gi).",
   "es": "{0}.{1} debe tener formato k8s quantity (p. ej.: 500m, 2, 512Mi, 4Gi).",
   "ja": "{0}.{1} は k8s quantity 形式である必要があります(例: 500m, 2, 512Mi, 4Gi)。",
   "ko": "{0}.{1} 는 k8s quantity 형식이어야 합니다(예: 500m, 2, 512Mi, 4Gi).",
   "re": "^(.+?)\\.(.+?)\\ 는\\ k8s\\ quantity\\ 형식이어야\\ 합니다\\(예:\\ 500m,\\ 2,\\ 512Mi,\\ 4Gi\\)\\.$",
   "zh": "{0}.{1} 必须是 k8s quantity 格式(例如:500m, 2, 512Mi, 4Gi)。"
  },
  {
   "en": "{0}.{1} must be a number.",
   "es": "{0}.{1} debe ser un número.",
   "ja": "{0}.{1} は数値である必要があります。",
   "ko": "{0}.{1} 는 숫자여야 합니다.",
   "re": "^(.+?)\\.(.+?)\\ 는\\ 숫자여야\\ 합니다\\.$",
   "zh": "{0}.{1} 必须是数字。"
  },
  {
   "en": "{0}.{1} must not exceed {2} characters.",
   "es": "{0}.{1} no puede superar los {2} caracteres.",
   "ja": "{0}.{1} は {2} 文字を超えることはできません。",
   "ko": "{0}.{1} 은(는) {2}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\.(.+?)\\ 은\\(는\\)\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0}.{1} 不能超过 {2} 个字符。"
  },
  {
   "en": "The {0}.{1} field must be a string.",
   "es": "El campo {0}.{1} debe ser una cadena de texto.",
   "ja": "{0}.{1} フィールド は文字列である必要があります。",
   "ko": "{0}.{1} 필드는 문자열이어야 합니다.",
   "re": "^(.+?)\\.(.+?)\\ 필드는\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0}.{1} 字段 必须是字符串。"
  },
  {
   "en": "{0}/{1} has no '{2}<version>' tag.",
   "es": "{0}/{1} no tiene la etiqueta '{2}<versión>'.",
   "ja": "{0}/{1} に '{2}<版>' タグがありません。",
   "ko": "{0}/{1} 에 '{2}<판>' 태그가 없습니다.",
   "re": "^(.+?)/(.+?)\\ 에\\ '(.+?)<판>'\\ 태그가\\ 없습니다\\.$",
   "zh": "{0}/{1} 没有 '{2}<版本>' 标签。"
  },
  {
   "en": "{0}/{1} has no Pod in Running status.",
   "es": "{0}/{1} no tiene ningún Pod en estado Running.",
   "ja": "{0}/{1} に Running 状態の Pod がありません。",
   "ko": "{0}/{1} 에 Running 상태의 pod 이 없습니다.",
   "re": "^(.+?)/(.+?)\\ 에\\ Running\\ 상태의\\ pod\\ 이\\ 없습니다\\.$",
   "zh": "{0}/{1} 没有处于 Running 状态的 Pod。"
  },
  {
   "en": "{0}/{1}@{2} has no files to import.",
   "es": "{0}/{1}@{2} no tiene archivos para importar.",
   "ja": "{0}/{1}@{2} に取り込むファイルがありません。",
   "ko": "{0}/{1}@{2} 에 가져올 파일이 없습니다.",
   "re": "^(.+?)/(.+?)@(.+?)\\ 에\\ 가져올\\ 파일이\\ 없습니다\\.$",
   "zh": "{0}/{1}@{2} 中没有可导入的文件。"
  },
  {
   "en": "{0}/{1}@{2} has too many files ({3}).",
   "es": "{0}/{1}@{2} tiene demasiados archivos ({3}).",
   "ja": "{0}/{1}@{2} のファイルが多すぎます({3} 個)。",
   "ko": "{0}/{1}@{2} 의 파일이 너무 많습니다({3}개).",
   "re": "^(.+?)/(.+?)@(.+?)\\ 의\\ 파일이\\ 너무\\ 많습니다\\((.+?)개\\)\\.$",
   "zh": "{0}/{1}@{2} 中的文件过多({3} 个)。"
  },
  {
   "en": "A file in {0}/{1}@{2} is too large.",
   "es": "Un archivo de {0}/{1}@{2} es demasiado grande.",
   "ja": "{0}/{1}@{2} のファイルが大きすぎます。",
   "ko": "{0}/{1}@{2} 의 파일이 너무 큽니다.",
   "re": "^(.+?)/(.+?)@(.+?)\\ 의\\ 파일이\\ 너무\\ 큽니다\\.$",
   "zh": "{0}/{1}@{2} 中的文件过大。"
  },
  {
   "en": "{0}: must have five fields: <role> <repo> <ref> <sha> <dirs>.",
   "es": "{0}: debe tener cinco campos: <role> <repo> <ref> <sha> <dirs>.",
   "ja": "{0}: <role> <repo> <ref> <sha> <dirs> の 5 項目である必要があります。",
   "ko": "{0}: <role> <repo> <ref> <sha> <dirs> 다섯 칸이어야 합니다.",
   "re": "^(.+?):\\ <role>\\ <repo>\\ <ref>\\ <sha>\\ <dirs>\\ 다섯\\ 칸이어야\\ 합니다\\.$",
   "zh": "{0}:必须是 <role> <repo> <ref> <sha> <dirs> 五项。"
  },
  {
   "en": "{0}: JSON syntax — {1}",
   "es": "{0}: sintaxis JSON — {1}",
   "ja": "{0}: JSON 構文 — {1}",
   "ko": "{0}: JSON 문법 — {1}",
   "re": "^(.+?):\\ JSON\\ 문법\\ —\\ (.+?)$",
   "zh": "{0}: JSON 语法 — {1}"
  },
  {
   "en": "{0}: must satisfy min ≤ mean ≤ max.",
   "es": "{0}: debe cumplir min ≤ mean ≤ max.",
   "ja": "{0}: min ≤ mean ≤ max である必要があります。",
   "ko": "{0}: min ≤ mean ≤ max 여야 합니다.",
   "re": "^(.+?):\\ min\\ ≤\\ mean\\ ≤\\ max\\ 여야\\ 합니다\\.$",
   "zh": "{0}:必须满足 min ≤ mean ≤ max。"
  },
  {
   "en": "{0}: the ref is wrong: {1}",
   "es": "{0}: el ref es incorrecto: {1}",
   "ja": "{0}: ref が正しくありません: {1}",
   "ko": "{0}: ref 가 틀립니다: {1}",
   "re": "^(.+?):\\ ref\\ 가\\ 틀립니다:\\ (.+?)$",
   "zh": "{0}:ref 有误:{1}"
  },
  {
   "en": "{0}: repo must be <organization>/<repository>: {1}",
   "es": "{0}: repo debe ser <organización>/<repositorio>: {1}",
   "ja": "{0}: repo は <組織>/<リポジトリ> である必要があります: {1}",
   "ko": "{0}: repo 는 <조직>/<저장소> 입니다: {1}",
   "re": "^(.+?):\\ repo\\ 는\\ <조직>/<저장소>\\ 입니다:\\ (.+?)$",
   "zh": "{0}:repo 必须是 <组织>/<仓库>:{1}"
  },
  {
   "en": "{0}: role must be one of {1}: {2}",
   "es": "{0}: role debe ser uno de {1}: {2}",
   "ja": "{0}: role は {1} のいずれかである必要があります: {2}",
   "ko": "{0}: role 은 {1} 중 하나입니다: {2}",
   "re": "^(.+?):\\ role\\ 은\\ (.+?)\\ 중\\ 하나입니다:\\ (.+?)$",
   "zh": "{0}:role 必须是 {1} 之一:{2}"
  },
  {
   "en": "{0}: sha must be a 40-character commit: {1}",
   "es": "{0}: sha debe ser un commit de 40 caracteres: {1}",
   "ja": "{0}: sha は 40 桁のコミットである必要があります: {1}",
   "ko": "{0}: sha 는 40자리 커밋입니다: {1}",
   "re": "^(.+?):\\ sha\\ 는\\ 40자리\\ 커밋입니다:\\ (.+?)$",
   "zh": "{0}:sha 必须是 40 位的提交:{1}"
  },
  {
   "en": "{0}: size must be an integer of 0 or greater.",
   "es": "{0}: size debe ser un entero igual o mayor que 0.",
   "ja": "{0}: size は 0 以上の整数である必要があります。",
   "ko": "{0}: size 는 0 이상의 정수여야 합니다.",
   "re": "^(.+?):\\ size\\ 는\\ 0\\ 이상의\\ 정수여야\\ 합니다\\.$",
   "zh": "{0}:size 必须是大于或等于 0 的整数。"
  },
  {
   "en": "{0}: {1} value range",
   "es": "{0}: rango de valores de {1}",
   "ja": "{0}: {1} の値の範囲",
   "ko": "{0}: {1} 값 범위",
   "re": "^(.+?):\\ (.+?)\\ 값\\ 범위$",
   "zh": "{0}: {1} 取值范围"
  },
  {
   "en": "{0}: {1} scale (0–2)",
   "es": "{0}: escala de {1} (0–2)",
   "ja": "{0}: {1} 倍率(0~2)",
   "ko": "{0}: {1} 배율 (0~2)",
   "re": "^(.+?):\\ (.+?)\\ 배율\\ \\(0\\~2\\)$",
   "zh": "{0}: {1} 倍率(0~2)"
  },
  {
   "en": "{0}: {1} mean · SD",
   "es": "{0}: media · DE de {1}",
   "ja": "{0}: {1} 平均・SD",
   "ko": "{0}: {1} 평균·SD",
   "re": "^(.+?):\\ (.+?)\\ 평균·SD$",
   "zh": "{0}: {1} 平均值 · SD"
  },
  {
   "en": "{0}: must be an object",
   "es": "{0}: debe ser un objeto",
   "ja": "{0}: オブジェクトである必要があります",
   "ko": "{0}: 객체여야 함",
   "re": "^(.+?):\\ 객체여야\\ 함$",
   "zh": "{0}: 必须是对象"
  },
  {
   "en": "{0}: missing trailing newline",
   "es": "{0}: falta el salto de línea final",
   "ja": "{0}: 末尾の改行がありません",
   "ko": "{0}: 마지막 줄바꿈이 없습니다",
   "re": "^(.+?):\\ 마지막\\ 줄바꿈이\\ 없습니다$",
   "zh": "{0}: 缺少末尾换行"
  },
  {
   "en": "{0}: this is inside the folder of version {1} — writing here would change that version's contents. Write only with force=true.",
   "es": "{0}: está dentro de la carpeta de la versión {1}; escribir aquí cambiaría el contenido de esa versión. Solo se escribe con force=true.",
   "ja": "{0}: バージョン {1} のフォルダー内です — 書き込むとそのバージョンの内容が変わります。force=true の場合のみ書き込めます。",
   "ko": "{0}: 버전 {1} 의 폴더 안입니다 — 쓰면 그 버전의 내용이 바뀝니다. force=true 로만 씁니다.",
   "re": "^(.+?):\\ 버전\\ (.+?)\\ 의\\ 폴더\\ 안입니다\\ —\\ 쓰면\\ 그\\ 버전의\\ 내용이\\ 바뀝니다\\.\\ force=true\\ 로만\\ 씁니다\\.$",
   "zh": "{0}:位于版本 {1} 的文件夹内 — 写入会更改该版本的内容。仅在 force=true 时才可写入。"
  },
  {
   "en": "{0}: a new phenotype requires label (display name)",
   "es": "{0}: un fenotipo nuevo requiere label (nombre visible)",
   "ja": "{0}: 新しい表現型には label(表示名)が必要",
   "ko": "{0}: 새 표현형은 label(표시 이름)이 필요",
   "re": "^(.+?):\\ 새\\ 표현형은\\ label\\(표시\\ 이름\\)이\\ 필요$",
   "zh": "{0}: 新表型需要 label(显示名称)"
  },
  {
   "en": "{0}: unknown metric {1}",
   "es": "{0}: métrica desconocida {1}",
   "ja": "{0}: 不明な指標 {1}",
   "ko": "{0}: 알 수 없는 지표 {1}",
   "re": "^(.+?):\\ 알\\ 수\\ 없는\\ 지표\\ (.+?)$",
   "zh": "{0}: 未知指标 {1}"
  },
  {
   "en": "{0}: none",
   "es": "{0}: ninguno",
   "ja": "{0}: なし",
   "ko": "{0}: 없음",
   "re": "^(.+?):\\ 없음$",
   "zh": "{0}: 无"
  },
  {
   "en": "{0}: affected side is l/r",
   "es": "{0}: el lado afectado es l/r",
   "ja": "{0}: 患側は l/r",
   "ko": "{0}: 영향측은 l/r",
   "re": "^(.+?):\\ 영향측은\\ l/r$",
   "zh": "{0}: 患侧为 l/r"
  },
  {
   "en": "{0}: source",
   "es": "{0}: fuente",
   "ja": "{0}: 出典",
   "ko": "{0}: 출처",
   "re": "^(.+?):\\ 출처$",
   "zh": "{0}: 来源"
  },
  {
   "en": "{0}: the file is too large.",
   "es": "{0}: el archivo es demasiado grande.",
   "ja": "{0}: ファイルが大きすぎます。",
   "ko": "{0}: 파일이 너무 큽니다.",
   "re": "^(.+?):\\ 파일이\\ 너무\\ 큽니다\\.$",
   "zh": "{0}:文件过大。"
  },
  {
   "en": "{0}: the package folder is wrong: {1}",
   "es": "{0}: la carpeta del paquete es incorrecta: {1}",
   "ja": "{0}: パッケージフォルダーが正しくありません: {1}",
   "ko": "{0}: 패키지 폴더가 틀립니다: {1}",
   "re": "^(.+?):\\ 패키지\\ 폴더가\\ 틀립니다:\\ (.+?)$",
   "zh": "{0}:包文件夹有误:{1}"
  },
  {
   "en": "{0}[0].quantity is required.",
   "es": "{0}[0].quantity es obligatorio.",
   "ja": "{0}[0].quantity は必須です。",
   "ko": "{0}[0].quantity 는 필수입니다.",
   "re": "^(.+?)\\[0\\]\\.quantity\\ 는\\ 필수입니다\\.$",
   "zh": "{0}[0].quantity 为必填项。"
  },
  {
   "en": "{0}[0].type must not exceed {1} characters.",
   "es": "{0}[0].type no puede superar los {1} caracteres.",
   "ja": "{0}[0].type は {1} 文字を超えることはできません。",
   "ko": "{0}[0].type 은 {1}자를 넘을 수 없습니다.",
   "re": "^(.+?)\\[0\\]\\.type\\ 은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "{0}[0].type 不能超过 {1} 个字符。"
  },
  {
   "en": "{0}[0].type must be a string.",
   "es": "{0}[0].type debe ser una cadena de texto.",
   "ja": "{0}[0].type は文字列である必要があります。",
   "ko": "{0}[0].type 은 문자열이어야 합니다.",
   "re": "^(.+?)\\[0\\]\\.type\\ 은\\ 문자열이어야\\ 합니다\\.$",
   "zh": "{0}[0].type 必须是字符串。"
  },
  {
   "en": "{0}[0].type cannot be empty.",
   "es": "{0}[0].type no puede estar vacío.",
   "ja": "{0}[0].type は空にできません。",
   "ko": "{0}[0].type 은 비어 있을 수 없습니다.",
   "re": "^(.+?)\\[0\\]\\.type\\ 은\\ 비어\\ 있을\\ 수\\ 없습니다\\.$",
   "zh": "{0}[0].type 不能为空。"
  },
  {
   "en": "Failed to upload {0} files: {1} — {2}",
   "es": "No se pudieron subir {0} archivos: {1} — {2}",
   "ja": "{0} 個のファイルをアップロードできませんでした: {1} — {2}",
   "ko": "{0}개 파일을 올리지 못했습니다: {1} — {2}",
   "re": "^(.+?)개\\ 파일을\\ 올리지\\ 못했습니다:\\ (.+?)\\ —\\ (.+?)$",
   "zh": "{0} 个文件上传失败:{1} — {2}"
  },
  {
   "en": "Failed to republish {0} feature views.",
   "es": "No se pudieron volver a publicar {0} vistas de características.",
   "ja": "{0} 個のフィーチャービューを再公開できませんでした。",
   "ko": "{0}개 피처 뷰를 다시 게시하지 못했습니다.",
   "re": "^(.+?)개\\ 피처\\ 뷰를\\ 다시\\ 게시하지\\ 못했습니다\\.$",
   "zh": "{0} 个特征视图重新发布失败。"
  },
  {
   "en": "Option {0}",
   "es": "Opción {0}",
   "ja": "{0} 番を選択",
   "ko": "{0}번 선택",
   "re": "^(.+?)번\\ 선택$",
   "zh": "选择第 {0} 项"
  },
  {
   "en": "'{1}' permission is required for {0}.",
   "es": "Se requiere el permiso '{1}' para {0}.",
   "ja": "{0} には '{1}' 権限が必要です。",
   "ko": "{0}에는 '{1}' 권한이 필요합니다.",
   "re": "^(.+?)에는\\ '(.+?)'\\ 권한이\\ 필요합니다\\.$",
   "zh": "{0} 需要 '{1}' 权限。"
  },
  {
   "en": "{0} can only be done by the dev environment owner or an admin member (or requires the '{1}' permission).",
   "es": "{0} solo puede ser realizado por el propietario del entorno de desarrollo o un miembro administrador (o se requiere el permiso '{1}').",
   "ja": "{0} は開発環境の所有者または管理者メンバーのみ実行できます(または '{1}' 権限が必要です)。",
   "ko": "{0}은(는) 개발환경 소유자 또는 관리자 멤버만 할 수 있습니다(또는 '{1}' 권한이 필요합니다).",
   "re": "^(.+?)은\\(는\\)\\ 개발환경\\ 소유자\\ 또는\\ 관리자\\ 멤버만\\ 할\\ 수\\ 있습니다\\(또는\\ '(.+?)'\\ 권한이\\ 필요합니다\\)\\.$",
   "zh": "{0} 仅限开发环境所有者或管理员成员操作(或需要 '{1}' 权限)。"
  },
  {
   "en": "{0} can only be done by the dev environment owner or a member (or requires the '{1}' permission).",
   "es": "{0} solo puede ser realizado por el propietario o un miembro del entorno de desarrollo (o se requiere el permiso '{1}').",
   "ja": "{0} は開発環境の所有者またはメンバーのみ実行できます(または '{1}' 権限が必要です)。",
   "ko": "{0}은(는) 개발환경 소유자 또는 멤버만 할 수 있습니다(또는 '{1}' 권한이 필요합니다).",
   "re": "^(.+?)은\\(는\\)\\ 개발환경\\ 소유자\\ 또는\\ 멤버만\\ 할\\ 수\\ 있습니다\\(또는\\ '(.+?)'\\ 권한이\\ 필요합니다\\)\\.$",
   "zh": "{0} 仅限开发环境所有者或成员操作(或需要 '{1}' 权限)。"
  },
  {
   "en": "{0} can only be done by an admin or a holder of the '{1}' permission.",
   "es": "{0} solo puede ser realizado por un administrador o por quien tenga el permiso '{1}'.",
   "ja": "{0} は管理者または '{1}' 権限の保持者のみ実行できます。",
   "ko": "{0}은(는) 관리자 또는 '{1}' 권한 보유자만 할 수 있습니다.",
   "re": "^(.+?)은\\(는\\)\\ 관리자\\ 또는\\ '(.+?)'\\ 권한\\ 보유자만\\ 할\\ 수\\ 있습니다\\.$",
   "zh": "{0} 仅限管理员或拥有 '{1}' 权限的用户操作。"
  },
  {
   "en": "Only admins can register or edit {0}.",
   "es": "Solo los administradores pueden registrar o modificar {0}.",
   "ja": "{0} の登録・編集は管理者のみ可能です。",
   "ko": "{0}은(는) 관리자만 등록 · 수정할 수 있습니다.",
   "re": "^(.+?)은\\(는\\)\\ 관리자만\\ 등록\\ ·\\ 수정할\\ 수\\ 있습니다\\.$",
   "zh": "仅管理员可以注册或修改 {0}。"
  },
  {
   "en": "{0} can only be done by an admin.",
   "es": "{0} solo puede ser realizado por un administrador.",
   "ja": "{0} は管理者のみ実行できます。",
   "ko": "{0}은(는) 관리자만 할 수 있습니다.",
   "re": "^(.+?)은\\(는\\)\\ 관리자만\\ 할\\ 수\\ 있습니다\\.$",
   "zh": "{0} 仅限管理员操作。"
  },
  {
   "en": "{0} can only be changed by its creator or an admin.",
   "es": "{0} solo puede ser modificado por su creador o por un administrador.",
   "ja": "{0} は作成者または管理者のみ変更できます。",
   "ko": "{0}은(는) 만든 사람이나 관리자만 바꿀 수 있습니다.",
   "re": "^(.+?)은\\(는\\)\\ 만든\\ 사람이나\\ 관리자만\\ 바꿀\\ 수\\ 있습니다\\.$",
   "zh": "{0} 仅限创建者或管理员修改。"
  },
  {
   "en": "{0} can only be changed by the person who ran it or an admin.",
   "es": "{0} solo puede ser modificado por quien lo ejecutó o por un administrador.",
   "ja": "{0} は実行した本人または管理者のみ変更できます。",
   "ko": "{0}은(는) 실행한 사람이나 관리자만 바꿀 수 있습니다.",
   "re": "^(.+?)은\\(는\\)\\ 실행한\\ 사람이나\\ 관리자만\\ 바꿀\\ 수\\ 있습니다\\.$",
   "zh": "{0} 仅限执行者或管理员修改。"
  },
  {
   "en": "{0} was not found.",
   "es": "No se encontró {0}.",
   "ja": "{0} が見つかりません。",
   "ko": "{0}을(를) 찾을 수 없습니다.",
   "re": "^(.+?)을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到 {0}。"
  },
  {
   "en": "Blocked by guardrail: {0}",
   "es": "Bloqueado por el guardrail: {0}",
   "ja": "ガードレールによりブロックされました: {0}",
   "ko": "가드레일 차단: {0}",
   "re": "^가드레일\\ 차단:\\ (.+?)$",
   "zh": "已被护栏拦截: {0}"
  },
  {
   "en": "Audit log '{0}' was not found.",
   "es": "No se encontró el registro de auditoría '{0}'.",
   "ja": "監査ログ '{0}' が見つかりません。",
   "ko": "감사 로그 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^감사\\ 로그\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到审计日志 '{0}'。"
  },
  {
   "en": "There are two {0} with the same name: {1}",
   "es": "Hay dos {0} con el mismo nombre: {1}",
   "ja": "同じ名前の {0} が2つあります: {1}",
   "ko": "같은 이름의 {0} 가 둘 있습니다: {1}",
   "re": "^같은\\ 이름의\\ (.+?)\\ 가\\ 둘\\ 있습니다:\\ (.+?)$",
   "zh": "存在两个同名的 {0}: {1}"
  },
  {
   "en": "A file with the same name already exists: {0}",
   "es": "Ya existe un archivo con el mismo nombre: {0}",
   "ja": "同じ名前のファイルが既に存在します: {0}",
   "ko": "같은 이름의 파일이 이미 있습니다: {0}",
   "re": "^같은\\ 이름의\\ 파일이\\ 이미\\ 있습니다:\\ (.+?)$",
   "zh": "已存在同名文件: {0}"
  },
  {
   "en": "Development template '{0}' was not found.",
   "es": "No se encontró la plantilla de desarrollo '{0}'.",
   "ja": "開発テンプレート '{0}' が見つかりません。",
   "ko": "개발 템플릿 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^개발\\ 템플릿\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到开发模板 '{0}'。"
  },
  {
   "en": "Dev environment '{0} {1}' already exists.",
   "es": "El entorno de desarrollo '{0} {1}' ya existe.",
   "ja": "開発環境 '{0} {1}' は既に存在します。",
   "ko": "개발 환경 '{0} {1}' 은(는) 이미 존재합니다.",
   "re": "^개발\\ 환경\\ '(.+?)\\ (.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "开发环境 '{0} {1}' 已存在。"
  },
  {
   "en": "Cannot delete dev environment '{0}' because other resources reference it.",
   "es": "No se puede eliminar el entorno de desarrollo '{0}' porque hay recursos que lo referencian.",
   "ja": "開発環境 '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "개발 환경 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^개발\\ 환경\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用开发环境 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Dev environment '{0}' was not found.",
   "es": "No se encontró el entorno de desarrollo '{0}'.",
   "ja": "開発環境 '{0}' が見つかりません。",
   "ko": "개발 환경 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^개발\\ 환경\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到开发环境 '{0}'。"
  },
  {
   "en": "Dev environment '{0}' has no '{1}' tag. Add the tag in the dev environment settings.",
   "es": "El entorno de desarrollo '{0}' no tiene la etiqueta '{1}'. Añada la etiqueta en la configuración del entorno de desarrollo.",
   "ja": "開発環境 '{0}' に '{1}' タグがありません。開発環境の設定でタグを付けてください。",
   "ko": "개발환경 '{0}' 에 '{1}' 태그가 없습니다 — 개발환경 설정에서 태그를 다세요.",
   "re": "^개발환경\\ '(.+?)'\\ 에\\ '(.+?)'\\ 태그가\\ 없습니다\\ —\\ 개발환경\\ 설정에서\\ 태그를\\ 다세요\\.$",
   "zh": "开发环境 '{0}' 没有 '{1}' 标签,请在开发环境设置中添加标签。"
  },
  {
   "en": "Volume '{1}' attached to dev environment '{0}' was not found.",
   "es": "No se encontró el volumen '{1}' conectado al entorno de desarrollo '{0}'.",
   "ja": "開発環境 '{0}' に接続されたボリューム '{1}' が見つかりません。",
   "ko": "개발환경 '{0}' 에 연결된 볼륨 '{1}' 을(를) 찾을 수 없습니다.",
   "re": "^개발환경\\ '(.+?)'\\ 에\\ 연결된\\ 볼륨\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到连接到开发环境 '{0}' 的卷 '{1}'。"
  },
  {
   "en": "Dev environment '{0}' has no repository attached.",
   "es": "El entorno de desarrollo '{0}' no tiene ningún repositorio conectado.",
   "ja": "開発環境 '{0}' に接続されたリポジトリがありません。",
   "ko": "개발환경 '{0}' 에 연결된 저장소가 없습니다.",
   "re": "^개발환경\\ '(.+?)'\\ 에\\ 연결된\\ 저장소가\\ 없습니다\\.$",
   "zh": "开发环境 '{0}' 没有关联的仓库。"
  },
  {
   "en": "You do not have permission to access dev environment '{0}'.",
   "es": "No tiene permiso para acceder al entorno de desarrollo '{0}'.",
   "ja": "開発環境 '{0}' にアクセスする権限がありません。",
   "ko": "개발환경 '{0}' 에 접근할 권한이 없습니다.",
   "re": "^개발환경\\ '(.+?)'\\ 에\\ 접근할\\ 권한이\\ 없습니다\\.$",
   "zh": "您没有访问开发环境 '{0}' 的权限。"
  },
  {
   "en": "User template image saved from dev environment '{0}'",
   "es": "Imagen de plantilla de usuario guardada desde el entorno de desarrollo '{0}'",
   "ja": "開発環境 '{0}' から保存したユーザーテンプレートイメージ",
   "ko": "개발환경 '{0}' 에서 저장한 사용자 템플릿 이미지",
   "re": "^개발환경\\ '(.+?)'\\ 에서\\ 저장한\\ 사용자\\ 템플릿\\ 이미지$",
   "zh": "从开发环境 '{0}' 保存的用户模板镜像"
  },
  {
   "en": "Dev environment '{0}' was not found.",
   "es": "No se encontró el entorno de desarrollo '{0}'.",
   "ja": "開発環境 '{0}' が見つかりません。",
   "ko": "개발환경 '{0}' 을 찾을 수 없습니다.",
   "re": "^개발환경\\ '(.+?)'\\ 을\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到开发环境 '{0}'。"
  },
  {
   "en": "Dev environment '{0}' was not found.",
   "es": "No se encontró el entorno de desarrollo '{0}'.",
   "ja": "開発環境 '{0}' が見つかりません。",
   "ko": "개발환경 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^개발환경\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到开发环境 '{0}'。"
  },
  {
   "en": "Member '{1}' of dev environment '{0}' was not found.",
   "es": "No se encontró el miembro '{1}' del entorno de desarrollo '{0}'.",
   "ja": "開発環境 '{0}' のメンバー '{1}' が見つかりません。",
   "ko": "개발환경 '{0}' 의 멤버 '{1}' 을(를) 찾을 수 없습니다.",
   "re": "^개발환경\\ '(.+?)'\\ 의\\ 멤버\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到开发环境 '{0}' 的成员 '{1}'。"
  },
  {
   "en": "Dev environment '{0}' has no deployment status.",
   "es": "El entorno de desarrollo '{0}' no tiene estado de despliegue.",
   "ja": "開発環境 '{0}' のデプロイ状態がありません。",
   "ko": "개발환경 '{0}' 의 배포 상태가 없습니다.",
   "re": "^개발환경\\ '(.+?)'\\ 의\\ 배포\\ 상태가\\ 없습니다\\.$",
   "zh": "开发环境 '{0}' 没有部署状态。"
  },
  {
   "en": "Request '{1}' of dev environment '{0}' was not found.",
   "es": "No se encontró la solicitud '{1}' del entorno de desarrollo '{0}'.",
   "ja": "開発環境 '{0}' のリクエスト '{1}' が見つかりません。",
   "ko": "개발환경 '{0}' 의 신청 '{1}' 을(를) 찾을 수 없습니다.",
   "re": "^개발환경\\ '(.+?)'\\ 의\\ 신청\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到开发环境 '{0}' 的申请 '{1}'。"
  },
  {
   "en": "Dev environment '{0}' is not a template.",
   "es": "El entorno de desarrollo '{0}' no es una plantilla.",
   "ja": "開発環境 '{0}' はテンプレートではありません。",
   "ko": "개발환경 '{0}' 의 템플릿이 아닙니다.",
   "re": "^개발환경\\ '(.+?)'\\ 의\\ 템플릿이\\ 아닙니다\\.$",
   "zh": "开发环境 '{0}' 不是模板。"
  },
  {
   "en": "Could not read {0} from the dev environment repository: {1}",
   "es": "No se pudo leer {0} del repositorio del entorno de desarrollo: {1}",
   "ja": "開発環境リポジトリの {0} を読み取れませんでした: {1}",
   "ko": "개발환경 저장소 {0} 를 읽지 못했습니다: {1}",
   "re": "^개발환경\\ 저장소\\ (.+?)\\ 를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取开发环境仓库中的 {0}: {1}"
  },
  {
   "en": "Dev environment repository {0} has no {1}. Create it with sdd-agent lock.",
   "es": "El repositorio del entorno de desarrollo {0} no tiene {1}. Créelo con sdd-agent lock.",
   "ja": "開発環境リポジトリ {0} に {1} がありません。sdd-agent lock で作成してください。",
   "ko": "개발환경 저장소 {0} 에 {1} 가 없습니다 — sdd-agent lock 으로 만드세요.",
   "re": "^개발환경\\ 저장소\\ (.+?)\\ 에\\ (.+?)\\ 가\\ 없습니다\\ —\\ sdd\\-agent\\ lock\\ 으로\\ 만드세요\\.$",
   "zh": "开发环境仓库 {0} 中没有 {1},请使用 sdd-agent lock 创建。"
  },
  {
   "en": "Dev environment repository {0} has no {1}. Only dev environments containing the agent package (sdd-agent-kit) can be linked.",
   "es": "El repositorio del entorno de desarrollo {0} no tiene {1}. Solo se pueden vincular entornos de desarrollo que incluyan el paquete de agente (sdd-agent-kit).",
   "ja": "開発環境リポジトリ {0} に {1} がありません。エージェントパッケージ(sdd-agent-kit)を含む開発環境のみ連携できます。",
   "ko": "개발환경 저장소 {0} 에 {1} 가 없습니다 — 에이전트 패키지(sdd-agent-kit)를 담은 개발환경만 잇습니다.",
   "re": "^개발환경\\ 저장소\\ (.+?)\\ 에\\ (.+?)\\ 가\\ 없습니다\\ —\\ 에이전트\\ 패키지\\(sdd\\-agent\\-kit\\)를\\ 담은\\ 개발환경만\\ 잇습니다\\.$",
   "zh": "开发环境仓库 {0} 中没有 {1}。仅可关联包含智能体包(sdd-agent-kit)的开发环境。"
  },
  {
   "en": "Dev environment repository {0} has no working branch commits.",
   "es": "El repositorio del entorno de desarrollo {0} no tiene commits en la rama de trabajo.",
   "ja": "開発環境リポジトリ {0} に作業ブランチのコミットがありません。",
   "ko": "개발환경 저장소 {0} 에 작업 브랜치 커밋이 없습니다.",
   "re": "^개발환경\\ 저장소\\ (.+?)\\ 에\\ 작업\\ 브랜치\\ 커밋이\\ 없습니다\\.$",
   "zh": "开发环境仓库 {0} 没有工作分支的提交。"
  },
  {
   "en": "Could not create the dev environment repository: {0}",
   "es": "No se pudo crear el repositorio del entorno de desarrollo: {0}",
   "ja": "開発環境リポジトリを作成できませんでした: {0}",
   "ko": "개발환경 저장소를 만들지 못했습니다: {0}",
   "re": "^개발환경\\ 저장소를\\ 만들지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法创建开发环境仓库: {0}"
  },
  {
   "en": "Could not read the dev environment repository: {0}",
   "es": "No se pudo leer el repositorio del entorno de desarrollo: {0}",
   "ja": "開発環境リポジトリを読み取れませんでした: {0}",
   "ko": "개발환경 저장소를 읽지 못했습니다: {0}",
   "re": "^개발환경\\ 저장소를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取开发环境仓库: {0}"
  },
  {
   "en": "Could not read {0} in the dev environment repository: {1}",
   "es": "No se pudo leer {0} en el repositorio del entorno de desarrollo: {1}",
   "ja": "開発環境リポジトリの {0} を読み取れませんでした: {1}",
   "ko": "개발환경 저장소의 {0} 를 읽지 못했습니다: {1}",
   "re": "^개발환경\\ 저장소의\\ (.+?)\\ 를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取开发环境仓库中的 {0}: {1}"
  },
  {
   "en": "Cannot apply because personal information was detected: {0}.{1}",
   "es": "No se puede aplicar porque se detectó información personal: {0}.{1}",
   "ja": "個人情報が検出されたため適用できません: {0}.{1}",
   "ko": "개인정보가 탐지되어 적용할 수 없습니다: {0}.{1}",
   "re": "^개인정보가\\ 탐지되어\\ 적용할\\ 수\\ 없습니다:\\ (.+?)\\.(.+?)$",
   "zh": "检测到个人信息,无法应用:{0}.{1}"
  },
  {
   "en": "Search history '{0}' was not found.",
   "es": "No se encontró el historial de búsqueda '{0}'.",
   "ja": "検索履歴 '{0}' が見つかりません。",
   "ko": "검색 기록 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^검색\\ 기록\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到搜索记录 '{0}'。"
  },
  {
   "en": "Post '{0}' was not found.",
   "es": "No se encontró la publicación '{0}'.",
   "ja": "投稿 '{0}' が見つかりません。",
   "ko": "게시글 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^게시글\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到帖子 '{0}'。"
  },
  {
   "en": "Board '{0}' does not support comments.",
   "es": "El tablón '{0}' no admite comentarios.",
   "ja": "掲示板 '{0}' はコメントをサポートしていません。",
   "ko": "게시판 '{0}' 은(는) 댓글을 지원하지 않습니다.",
   "re": "^게시판\\ '(.+?)'\\ 은\\(는\\)\\ 댓글을\\ 지원하지\\ 않습니다\\.$",
   "zh": "公告板 '{0}' 不支持评论。"
  },
  {
   "en": "Board '{0}' was not found.",
   "es": "No se encontró el tablón '{0}'.",
   "ja": "掲示板 '{0}' が見つかりません。",
   "ko": "게시판 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^게시판\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到公告板 '{0}'。"
  },
  {
   "en": "Gate '{0}' was not found.",
   "es": "No se encontró la compuerta '{0}'.",
   "ja": "ゲート '{0}' が見つかりません。",
   "ko": "게이트 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^게이트\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到关卡 '{0}'。"
  },
  {
   "en": "Gateway Route '{0}' was not found.",
   "es": "No se encontró la Route del gateway '{0}'.",
   "ja": "ゲートウェイ Route '{0}' が見つかりません。",
   "ko": "게이트웨이 Route '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^게이트웨이\\ Route\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到网关 Route '{0}'。"
  },
  {
   "en": "Approval step '{0}' was not found.",
   "es": "No se encontró el paso de aprobación '{0}'.",
   "ja": "承認ステップ '{0}' が見つかりません。",
   "ko": "결재 단계 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^결재\\ 단계\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到审批步骤 '{0}'。"
  },
  {
   "en": "The number of approval steps cannot exceed {0}.",
   "es": "El número de pasos de aprobación no puede superar {0}.",
   "ja": "承認ステップは {0} 個を超えられません。",
   "ko": "결재 단계는 {0}개를 넘을 수 없습니다.",
   "re": "^결재\\ 단계는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "审批步骤不能超过 {0} 个。"
  },
  {
   "en": "Cannot delete approval form '{0}' because approval requests or form inputs reference it.",
   "es": "No se puede eliminar el formulario de aprobación '{0}' porque hay solicitudes de aprobación o entradas de formulario que lo referencian.",
   "ja": "承認フォーム '{0}' を参照している承認リクエストまたはフォーム入力があるため削除できません。",
   "ko": "결재 양식 '{0}' 을(를) 참조하는 결재 요청/양식 입력이 있어 삭제할 수 없습니다.",
   "re": "^결재\\ 양식\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 결재\\ 요청/양식\\ 입력이\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用审批表单 '{0}' 的审批请求或表单输入,无法删除。"
  },
  {
   "en": "Approval form '{0}' was not found.",
   "es": "No se encontró el formulario de aprobación '{0}'.",
   "ja": "承認フォーム '{0}' が見つかりません。",
   "ko": "결재 양식 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^결재\\ 양식\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到审批表单 '{0}'。"
  },
  {
   "en": "Approval request '{0}' was not found.",
   "es": "No se encontró la solicitud de aprobación '{0}'.",
   "ja": "承認リクエスト '{0}' が見つかりません。",
   "ko": "결재 요청 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^결재\\ 요청\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到审批请求 '{0}'。"
  },
  {
   "en": "Could not create the approval request ({0}): {1}",
   "es": "No se pudo crear la solicitud de aprobación ({0}): {1}",
   "ja": "承認リクエストを作成できませんでした({0}): {1}",
   "ko": "결재 요청을 만들지 못했습니다({0}): {1}",
   "re": "^결재\\ 요청을\\ 만들지\\ 못했습니다\\((.+?)\\):\\ (.+?)$",
   "zh": "无法创建审批请求({0}): {1}"
  },
  {
   "en": "Could not cancel the approval request: {0}",
   "es": "No se pudo cancelar la solicitud de aprobación: {0}",
   "ja": "承認リクエストをキャンセルできませんでした: {0}",
   "ko": "결재 요청을 취소하지 못했습니다: {0}",
   "re": "^결재\\ 요청을\\ 취소하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法取消审批请求: {0}"
  },
  {
   "en": "Approval line '{0}' has no approval steps. Specify approvers in approval line management.",
   "es": "La línea de aprobación '{0}' no tiene pasos de aprobación. Especifique los aprobadores en la gestión de líneas de aprobación.",
   "ja": "承認ライン '{0}' に承認ステップがありません。承認ライン管理で承認者を指定してください。",
   "ko": "결재선 '{0}' 에 결재 단계가 없습니다. 결재선 관리에서 승인자를 지정하세요.",
   "re": "^결재선\\ '(.+?)'\\ 에\\ 결재\\ 단계가\\ 없습니다\\.\\ 결재선\\ 관리에서\\ 승인자를\\ 지정하세요\\.$",
   "zh": "审批流程 '{0}' 没有审批步骤,请在审批流程管理中指定审批人。"
  },
  {
   "en": "Cannot delete approval line '{0}' because other resources reference it.",
   "es": "No se puede eliminar la línea de aprobación '{0}' porque hay recursos que lo referencian.",
   "ja": "承認ライン '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "결재선 '{0}' 을(를) 참조하는 결재 요청이 있어 삭제할 수 없습니다.",
   "re": "^결재선\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 결재\\ 요청이\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用审批流程 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Approval line '{0}' was not found.",
   "es": "No se encontró la línea de aprobación '{0}'.",
   "ja": "承認ライン '{0}' が見つかりません。",
   "ko": "결재선 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^결재선\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到审批流程 '{0}'。"
  },
  {
   "en": "Approval line {0} has no steps.",
   "es": "La línea de aprobación {0} no tiene pasos.",
   "ja": "承認ライン {0} にステップがありません。",
   "ko": "결재선 {0} 에 단계가 없습니다.",
   "re": "^결재선\\ (.+?)\\ 에\\ 단계가\\ 없습니다\\.$",
   "zh": "审批流程 {0} 没有步骤。"
  },
  {
   "en": "Path '{0}' does not exist.",
   "es": "La ruta '{0}' no existe.",
   "ja": "パス '{0}' が存在しません。",
   "ko": "경로 '{0}' 가 없습니다.",
   "re": "^경로\\ '(.+?)'\\ 가\\ 없습니다\\.$",
   "zh": "路径 '{0}' 不存在。"
  },
  {
   "en": "Path lookup failed: {0}",
   "es": "Error al consultar la ruta: {0}",
   "ja": "パスの取得に失敗しました: {0}",
   "ko": "경로 조회 실패: {0}",
   "re": "^경로\\ 조회\\ 실패:\\ (.+?)$",
   "zh": "路径查询失败: {0}"
  },
  {
   "en": "The path cannot exceed {0} characters.",
   "es": "La ruta no puede superar los {0} caracteres.",
   "ja": "パスは {0} 文字を超えられません。",
   "ko": "경로는 {0}자를 넘을 수 없습니다.",
   "re": "^경로는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "路径不能超过 {0} 个字符。"
  },
  {
   "en": "Admin Role ('{0}') can only be assigned or revoked by an admin.",
   "es": "El Role de administrador ('{0}') solo puede ser asignado o revocado por un administrador.",
   "ja": "管理者 Role('{0}')は管理者のみ割り当て・解除できます。",
   "ko": "관리자 Role('{0}')은 관리자만 배정하거나 해제할 수 있습니다.",
   "re": "^관리자\\ Role\\('(.+?)'\\)은\\ 관리자만\\ 배정하거나\\ 해제할\\ 수\\ 있습니다\\.$",
   "zh": "管理员 Role('{0}')仅可由管理员分配或撤销。"
  },
  {
   "en": "Failed to issue admin token ({0})",
   "es": "Error al emitir el token de administrador ({0})",
   "ja": "管理者トークンの発行に失敗しました({0})",
   "ko": "관리자 토큰 발급 실패({0})",
   "re": "^관리자\\ 토큰\\ 발급\\ 실패\\((.+?)\\)$",
   "zh": "签发管理员令牌失败({0})"
  },
  {
   "en": "The number of launch parameters cannot exceed {0}.",
   "es": "El número de parámetros de inicio no puede superar {0}.",
   "ja": "起動パラメーターは {0} 個を超えられません。",
   "ko": "구동 파라미터는 {0}개를 넘을 수 없습니다.",
   "re": "^구동\\ 파라미터는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "启动参数不能超过 {0} 个。"
  },
  {
   "en": "Permission '{0}' already exists.",
   "es": "Ya existe el permiso '{0}'.",
   "ja": "権限 '{0}' は既に存在します。",
   "ko": "권한 '{0}' 은(는) 이미 존재합니다.",
   "re": "^권한\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "权限 '{0}' 已存在。"
  },
  {
   "en": "Permission '{0}' was not found.",
   "es": "No se encontró el permiso '{0}'.",
   "ja": "権限 '{0}' が見つかりません。",
   "ko": "권한 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^권한\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到权限 '{0}'。"
  },
  {
   "en": "Could not revoke permissions: {0}",
   "es": "No se pudieron revocar los permisos: {0}",
   "ja": "権限を取り消せませんでした: {0}",
   "ko": "권한을 걷지 못했습니다: {0}",
   "re": "^권한을\\ 걷지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法撤销权限: {0}"
  },
  {
   "en": "Could not apply permissions: {0}",
   "es": "No se pudieron aplicar los permisos: {0}",
   "ja": "権限を反映できませんでした: {0}",
   "ko": "권한을 반영하지 못했습니다: {0}",
   "re": "^권한을\\ 반영하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法应用权限: {0}"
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
   "en": "The spec column is missing from the CSV header: {0}",
   "es": "La columna de especificación no está en el encabezado CSV: {0}",
   "ja": "規格カラムが CSV ヘッダーにありません: {0}",
   "ko": "규격 컬럼이 CSV 헤더에 없습니다: {0}",
   "re": "^규격\\ 컬럼이\\ CSV\\ 헤더에\\ 없습니다:\\ (.+?)$",
   "zh": "CSV 表头中缺少规格列: {0}"
  },
  {
   "en": "actorKinds of rule #{0} can only use {1}.",
   "es": "actorKinds de la regla n.º {0} solo puede usar {1}.",
   "ja": "ルール {0} 番の actorKinds には {1} のみ使用できます。",
   "ko": "규칙 {0}번의 actorKinds 는 {1} 만 쓸 수 있습니다.",
   "re": "^규칙\\ (.+?)번의\\ actorKinds\\ 는\\ (.+?)\\ 만\\ 쓸\\ 수\\ 있습니다\\.$",
   "zh": "第 {0} 条规则的 actorKinds 只能使用 {1}。"
  },
  {
   "en": "effect of rule #{0} must be either allow or deny.",
   "es": "effect de la regla n.º {0} debe ser allow o deny.",
   "ja": "ルール {0} 番の effect は allow または deny のいずれかです。",
   "ko": "규칙 {0}번의 effect 는 allow · deny 중 하나입니다.",
   "re": "^규칙\\ (.+?)번의\\ effect\\ 는\\ allow\\ ·\\ deny\\ 중\\ 하나입니다\\.$",
   "zh": "第 {0} 条规则的 effect 必须是 allow 或 deny 之一。"
  },
  {
   "en": "{1} of rule #{0} allows up to {2} items.",
   "es": "{1} de la regla n.º {0} admite hasta {2} elementos.",
   "ja": "ルール {0} 番の {1} は {2} 個までです。",
   "ko": "규칙 {0}번의 {1} 는 {2}개까지입니다.",
   "re": "^규칙\\ (.+?)번의\\ (.+?)\\ 는\\ (.+?)개까지입니다\\.$",
   "zh": "第 {0} 条规则的 {1} 最多 {2} 个。"
  },
  {
   "en": "{1} of rule #{0} must be an array of strings.",
   "es": "{1} de la regla n.º {0} debe ser un arreglo de cadenas.",
   "ja": "ルール {0} 番の {1} は文字列の配列である必要があります。",
   "ko": "규칙 {0}번의 {1} 는 문자열 배열이어야 합니다.",
   "re": "^규칙\\ (.+?)번의\\ (.+?)\\ 는\\ 문자열\\ 배열이어야\\ 합니다\\.$",
   "zh": "第 {0} 条规则的 {1} 必须是字符串数组。"
  },
  {
   "en": "Rule #{0} is not an object.",
   "es": "La regla n.º {0} no es un objeto.",
   "ja": "ルール {0} 番がオブジェクトではありません。",
   "ko": "규칙 {0}번이 객체가 아닙니다.",
   "re": "^규칙\\ (.+?)번이\\ 객체가\\ 아닙니다\\.$",
   "zh": "第 {0} 条规则不是对象。"
  },
  {
   "en": "Up to {0} rules are allowed.",
   "es": "Se permiten hasta {0} reglas.",
   "ja": "ルールは {0} 個まで設定できます。",
   "ko": "규칙은 {0}개까지 둘 수 있습니다.",
   "re": "^규칙은\\ (.+?)개까지\\ 둘\\ 수\\ 있습니다\\.$",
   "zh": "规则最多可设置 {0} 条。"
  },
  {
   "en": "Namespace '{0}' does not exist in that cluster.",
   "es": "El espacio de nombres '{0}' no existe en ese clúster.",
   "ja": "そのクラスターにネームスペース '{0}' がありません。",
   "ko": "그 클러스터에 네임스페이스 '{0}' 가 없습니다.",
   "re": "^그\\ 클러스터에\\ 네임스페이스\\ '(.+?)'\\ 가\\ 없습니다\\.$",
   "zh": "该集群中不存在命名空间 '{0}'。"
  },
  {
   "en": "The group name must be 1 to {0} characters and cannot contain '/'.",
   "es": "El nombre del grupo debe tener entre 1 y {0} caracteres y no puede contener '/'.",
   "ja": "グループ名は 1~{0} 文字で、'/' は使用できません。",
   "ko": "그룹 이름은 1~{0}자이고 '/' 를 쓸 수 없습니다.",
   "re": "^그룹\\ 이름은\\ 1\\~(.+?)자이고\\ '/'\\ 를\\ 쓸\\ 수\\ 없습니다\\.$",
   "zh": "组名长度须为 1~{0} 个字符,且不能包含 '/'。"
  },
  {
   "en": "The period must be {0} days or less.",
   "es": "El período debe ser de {0} días o menos.",
   "ja": "期間は {0} 日以下である必要があります。",
   "ko": "기간은 {0}일 이하여야 합니다.",
   "re": "^기간은\\ (.+?)일\\ 이하여야\\ 합니다\\.$",
   "zh": "期限必须不超过 {0} 天。"
  },
  {
   "en": "{0}% similar to the expected answer",
   "es": "Similitud del {0}% con la respuesta esperada",
   "ja": "期待回答との類似度 {0}%",
   "ko": "기대 답변과 유사도 {0}%",
   "re": "^기대\\ 답변과\\ 유사도\\ (.+?)%$",
   "zh": "与预期答案相似度 {0}%"
  },
  {
   "en": "Memory '{0}' was not found.",
   "es": "No se encontró la memoria '{0}'.",
   "ja": "メモリ '{0}' が見つかりません。",
   "ko": "기억 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^기억\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到记忆 '{0}'。"
  },
  {
   "en": "Base image '{0}' does not exist.",
   "es": "La imagen base '{0}' no existe.",
   "ja": "ベースイメージ '{0}' が存在しません。",
   "ko": "기준 이미지 '{0}' 이(가) 존재하지 않습니다.",
   "re": "^기준\\ 이미지\\ '(.+?)'\\ 이\\(가\\)\\ 존재하지\\ 않습니다\\.$",
   "zh": "基础镜像 '{0}' 不存在。"
  },
  {
   "en": "You cannot grant a role you do not have: {0}. Please ask an admin.",
   "es": "No puede conceder un rol que usted no tiene: {0}. Solicítelo a un administrador.",
   "ja": "自分が持っていないロールは付与できません: {0} — 管理者に依頼してください。",
   "ko": "내가 가지지 않은 역할은 줄 수 없습니다: {0} — 관리자에게 요청하세요.",
   "re": "^내가\\ 가지지\\ 않은\\ 역할은\\ 줄\\ 수\\ 없습니다:\\ (.+?)\\ —\\ 관리자에게\\ 요청하세요\\.$",
   "zh": "无法授予您自己没有的角色: {0} — 请联系管理员。"
  },
  {
   "en": "Internal error: {0}",
   "es": "Error interno: {0}",
   "ja": "内部エラー: {0}",
   "ko": "내부 오류: {0}",
   "re": "^내부\\ 오류:\\ (.+?)$",
   "zh": "内部错误: {0}"
  },
  {
   "en": "Naver profile lookup failed ({0})",
   "es": "Error al consultar el perfil de Naver ({0})",
   "ja": "Naver プロフィールの取得に失敗しました({0})",
   "ko": "네이버 프로필 조회 실패({0})",
   "re": "^네이버\\ 프로필\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "Naver 个人资料查询失败({0})"
  },
  {
   "en": "Naver profile lookup failed: {0}",
   "es": "Error al consultar el perfil de Naver: {0}",
   "ja": "Naver プロフィールの取得に失敗しました: {0}",
   "ko": "네이버 프로필 조회 실패: {0}",
   "re": "^네이버\\ 프로필\\ 조회\\ 실패:\\ (.+?)$",
   "zh": "Naver 个人资料查询失败: {0}"
  },
  {
   "en": "Cannot connect to Naver: {0}",
   "es": "No se puede conectar con Naver: {0}",
   "ja": "Naver に接続できません: {0}",
   "ko": "네이버에 연결할 수 없습니다: {0}",
   "re": "^네이버에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到 Naver: {0}"
  },
  {
   "en": "Could not read the namespace list: {0}",
   "es": "No se pudo leer la lista de espacios de nombres: {0}",
   "ja": "ネームスペース一覧を読み取れませんでした: {0}",
   "ko": "네임스페이스 목록을 읽지 못했습니다: {0}",
   "re": "^네임스페이스\\ 목록을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取命名空间列表: {0}"
  },
  {
   "en": "Invalid namespace name: {0}",
   "es": "El nombre del espacio de nombres no es válido: {0}",
   "ja": "ネームスペース名が正しくありません: {0}",
   "ko": "네임스페이스 이름이 올바르지 않습니다: {0}",
   "re": "^네임스페이스\\ 이름이\\ 올바르지\\ 않습니다:\\ (.+?)$",
   "zh": "命名空间名称无效: {0}"
  },
  {
   "en": "Could not verify the namespace: {0}",
   "es": "No se pudo verificar el espacio de nombres: {0}",
   "ja": "ネームスペースを確認できませんでした: {0}",
   "ko": "네임스페이스를 확인하지 못했습니다: {0}",
   "re": "^네임스페이스를\\ 확인하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法确认命名空间: {0}"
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
   "en": "Node '{0}' was not found.",
   "es": "No se encontró el nodo '{0}'.",
   "ja": "ノード '{0}' が見つかりません。",
   "ko": "노드 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^노드\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到节点 '{0}'。"
  },
  {
   "en": "Node label '{0}' was not found.",
   "es": "No se encontró la etiqueta de nodo '{0}'.",
   "ja": "ノードラベル '{0}' が見つかりません。",
   "ko": "노드 라벨 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^노드\\ 라벨\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到节点标签 '{0}'。"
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
   "en": "Node code '{0}' already exists.",
   "es": "El código de nodo '{0}' ya existe.",
   "ja": "ノードコード '{0}' は既に存在します。",
   "ko": "노드 코드 '{0}' 가 이미 있습니다.",
   "re": "^노드\\ 코드\\ '(.+?)'\\ 가\\ 이미\\ 있습니다\\.$",
   "zh": "节点代码 '{0}' 已存在。"
  },
  {
   "en": "The '{0}' permission is required to manage other users' API keys.",
   "es": "Se requiere el permiso '{0}' para gestionar las claves de API de otros usuarios.",
   "ja": "他のユーザーの API キーを扱うには '{0}' 権限が必要です。",
   "ko": "다른 사용자의 API 키를 다루려면 '{0}' 권한이 필요합니다.",
   "re": "^다른\\ 사용자의\\ API\\ 키를\\ 다루려면\\ '(.+?)'\\ 권한이\\ 필요합니다\\.$",
   "zh": "管理其他用户的 API 密钥需要 '{0}' 权限。"
  },
  {
   "en": "Could not create the download URL: {0}",
   "es": "No se pudo crear la URL de descarga: {0}",
   "ja": "ダウンロード URL を作成できませんでした: {0}",
   "ko": "다운로드 URL 을 만들지 못했습니다: {0}",
   "re": "^다운로드\\ URL\\ 을\\ 만들지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法创建下载 URL: {0}"
  },
  {
   "en": "Dashboard '{0}' was not found.",
   "es": "No se encontró el panel '{0}'.",
   "ja": "ダッシュボード '{0}' が見つかりません。",
   "ko": "대시보드 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^대시보드\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到仪表板 '{0}'。"
  },
  {
   "en": "Conversation '{0}' was not found.",
   "es": "No se encontró la conversación '{0}'.",
   "ja": "会話 '{0}' が見つかりません。",
   "ko": "대화 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^대화\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到对话 '{0}'。"
  },
  {
   "en": "Imported from conversation {0}",
   "es": "Importado de la conversación {0}",
   "ja": "会話 {0} から取り込み",
   "ko": "대화 {0} 에서 가져옴",
   "re": "^대화\\ (.+?)\\ 에서\\ 가져옴$",
   "zh": "从对话 {0} 导入"
  },
  {
   "en": "Comment '{0}' was not found.",
   "es": "No se encontró el comentario '{0}'.",
   "ja": "コメント '{0}' が見つかりません。",
   "ko": "댓글 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^댓글\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到评论 '{0}'。"
  },
  {
   "en": "The data is {0}, which exceeds the download limit ({1}).",
   "es": "Los datos ocupan {0} y superan el límite de descarga ({1}).",
   "ja": "データが {0} で、ダウンロード上限({1})を超えています。",
   "ko": "데이터가 {0} 로 내려받기 상한({1})을 넘습니다.",
   "re": "^데이터가\\ (.+?)\\ 로\\ 내려받기\\ 상한\\((.+?)\\)을\\ 넘습니다\\.$",
   "zh": "数据大小为 {0},超过下载上限({1})。"
  },
  {
   "en": "Cannot delete dataset '{0}' because other resources reference it.",
   "es": "No se puede eliminar el conjunto de datos '{0}' porque hay recursos que lo referencian.",
   "ja": "データセット '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "데이터셋 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^데이터셋\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用数据集 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Dataset '{0}' was not found.",
   "es": "No se encontró el conjunto de datos '{0}'.",
   "ja": "データセット '{0}' が見つかりません。",
   "ko": "데이터셋 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^데이터셋\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到数据集 '{0}'。"
  },
  {
   "en": "Dataset id '{0}' already exists.",
   "es": "El id de conjunto de datos '{0}' ya existe.",
   "ja": "データセット ID '{0}' は既に存在します。",
   "ko": "데이터셋 id '{0}' 이(가) 이미 존재합니다.",
   "re": "^데이터셋\\ id\\ '(.+?)'\\ 이\\(가\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "数据集 id '{0}' 已存在。"
  },
  {
   "en": "Dataset secret {0} has no {1}.",
   "es": "El secreto del conjunto de datos {0} no tiene {1}.",
   "ja": "データセットシークレット {0} に {1} がありません。",
   "ko": "데이터셋 시크릿 {0} 에 {1} 가 없습니다.",
   "re": "^데이터셋\\ 시크릿\\ (.+?)\\ 에\\ (.+?)\\ 가\\ 없습니다\\.$",
   "zh": "数据集密钥 {0} 中没有 {1}。"
  },
  {
   "en": "Dataset secret {0} does not exist. Check that the dataset's object storage connection test succeeded.",
   "es": "El secreto del conjunto de datos {0} no existe. Compruebe que la prueba de conexión al almacenamiento de objetos del conjunto de datos haya sido correcta.",
   "ja": "データセットシークレット {0} が存在しません。データセットのオブジェクトストレージ接続テストが成功したか確認してください。",
   "ko": "데이터셋 시크릿 {0} 이 없습니다 — 데이터셋의 오브젝트 스토리지 연결 테스트가 성공했는지 확인하세요.",
   "re": "^데이터셋\\ 시크릿\\ (.+?)\\ 이\\ 없습니다\\ —\\ 데이터셋의\\ 오브젝트\\ 스토리지\\ 연결\\ 테스트가\\ 성공했는지\\ 확인하세요\\.$",
   "zh": "数据集密钥 {0} 不存在,请确认数据集的对象存储连接测试是否成功。"
  },
  {
   "en": "Failed to retrieve dataset secret ({0})",
   "es": "Error al consultar el secreto del conjunto de datos ({0})",
   "ja": "データセットシークレットの取得に失敗しました({0})",
   "ko": "데이터셋 시크릿 조회 실패({0})",
   "re": "^데이터셋\\ 시크릿\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询数据集密钥失败({0})"
  },
  {
   "en": "Failed to verify dataset access permission: {0}",
   "es": "Error al verificar el permiso de acceso al conjunto de datos: {0}",
   "ja": "データセットのアクセス権限の確認に失敗しました: {0}",
   "ko": "데이터셋 접근 권한 확인에 실패했습니다: {0}",
   "re": "^데이터셋\\ 접근\\ 권한\\ 확인에\\ 실패했습니다:\\ (.+?)$",
   "zh": "确认数据集访问权限失败: {0}"
  },
  {
   "en": "Cannot verify dataset access permission (no response from dataset-service): {0}",
   "es": "No se puede verificar el permiso de acceso al conjunto de datos (sin respuesta de dataset-service): {0}",
   "ja": "データセットのアクセス権限を確認できません(dataset-service から応答がありません): {0}",
   "ko": "데이터셋 접근 권한을 확인할 수 없습니다(dataset-service 응답 없음): {0}",
   "re": "^데이터셋\\ 접근\\ 권한을\\ 확인할\\ 수\\ 없습니다\\(dataset\\-service\\ 응답\\ 없음\\):\\ (.+?)$",
   "zh": "无法确认数据集访问权限(dataset-service 无响应): {0}"
  },
  {
   "en": "Cannot verify dataset access permission: {0}",
   "es": "No se puede verificar el permiso de acceso al conjunto de datos: {0}",
   "ja": "データセットのアクセス権限を確認できません: {0}",
   "ko": "데이터셋 접근 권한을 확인할 수 없습니다: {0}",
   "re": "^데이터셋\\ 접근\\ 권한을\\ 확인할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法确认数据集访问权限: {0}"
  },
  {
   "en": "Could not download the dataset file: {0}",
   "es": "No se pudo obtener el archivo del conjunto de datos: {0}",
   "ja": "データセットファイルを取得できませんでした: {0}",
   "ko": "데이터셋 파일을 받지 못했습니다: {0}",
   "re": "^데이터셋\\ 파일을\\ 받지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取数据集文件: {0}"
  },
  {
   "en": "Tool name '{0}' is duplicated.",
   "es": "El nombre de herramienta '{0}' está duplicado.",
   "ja": "ツール名 '{0}' が重複しています。",
   "ko": "도구 이름 '{0}' 이(가) 중복됩니다.",
   "re": "^도구\\ 이름\\ '(.+?)'\\ 이\\(가\\)\\ 중복됩니다\\.$",
   "zh": "工具名称 '{0}' 重复。"
  },
  {
   "en": "Tool catalog '{0}' was not found.",
   "es": "No se encontró el catálogo de herramientas '{0}'.",
   "ja": "ツールカタログ '{0}' が見つかりません。",
   "ko": "도구 카탈로그 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^도구\\ 카탈로그\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到工具目录 '{0}'。"
  },
  {
   "en": "Tool verdict: tool-service verdicts were not received {0} times in a row, so tool calls are blocked without asking for {1} seconds. {2}",
   "es": "Veredicto de herramienta: no se recibió el veredicto de tool-service {0} veces seguidas, por lo que las llamadas a herramientas se bloquean sin consultar durante {1} segundos. {2}",
   "ja": "ツール判定: tool-service の判定を {0} 回連続で受け取れなかったため、{1} 秒間は確認せずにツール呼び出しをブロックします — {2}",
   "ko": "도구 판정: tool-service 판정을 {0}번 잇달아 받지 못해 {1}초 동안 묻지 않고 도구 호출을 막습니다 — {2}",
   "re": "^도구\\ 판정:\\ tool\\-service\\ 판정을\\ (.+?)번\\ 잇달아\\ 받지\\ 못해\\ (.+?)초\\ 동안\\ 묻지\\ 않고\\ 도구\\ 호출을\\ 막습니다\\ —\\ (.+?)$",
   "zh": "工具判定: 连续 {0} 次未收到 tool-service 的判定结果,因此在 {1} 秒内不再询问并直接拦截工具调用 — {2}"
  },
  {
   "en": "The tool pack is not in the execution Pod: {0}",
   "es": "El paquete de herramientas no está en el Pod de ejecución: {0}",
   "ja": "ツールパックが実行 Pod にありません: {0}",
   "ko": "도구 팩이 실행 Pod 에 없습니다: {0}",
   "re": "^도구\\ 팩이\\ 실행\\ Pod\\ 에\\ 없습니다:\\ (.+?)$",
   "zh": "工具包不在执行 Pod 中: {0}"
  },
  {
   "en": "Tool call rejected — {0}: {1}",
   "es": "Llamada a herramienta rechazada — {0}: {1}",
   "ja": "ツール呼び出しが拒否されました — {0}: {1}",
   "ko": "도구 호출 거절 — {0}: {1}",
   "re": "^도구\\ 호출\\ 거절\\ —\\ (.+?):\\ (.+?)$",
   "zh": "工具调用被拒绝 — {0}: {1}"
  },
  {
   "en": "Up to {0} tools can be checked at a time.",
   "es": "Se pueden comprobar hasta {0} herramientas a la vez.",
   "ja": "ツールは一度に {0} 個まで確認できます。",
   "ko": "도구는 한 번에 {0}개까지 확인합니다.",
   "re": "^도구는\\ 한\\ 번에\\ (.+?)개까지\\ 확인합니다\\.$",
   "zh": "一次最多可检查 {0} 个工具。"
  },
  {
   "en": "Domain '{0}' already exists.",
   "es": "Ya existe el dominio '{0}'.",
   "ja": "ドメイン '{0}' は既に存在します。",
   "ko": "도메인 '{0}' 은(는) 이미 존재합니다.",
   "re": "^도메인\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "域 '{0}' 已存在。"
  },
  {
   "en": "Cannot delete domain '{0}' because other resources reference it.",
   "es": "No se puede eliminar el dominio '{0}' porque hay recursos que lo referencian.",
   "ja": "ドメイン '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "도메인 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^도메인\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用域 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Domain '{0}' was not found.",
   "es": "No se encontró el dominio '{0}'.",
   "ja": "ドメイン '{0}' が見つかりません。",
   "ko": "도메인 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^도메인\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到域 '{0}'。"
  },
  {
   "en": "Could not start the sync: {0}",
   "es": "No se pudo iniciar la sincronización: {0}",
   "ja": "同期を開始できませんでした: {0}",
   "ko": "동기화를 시작하지 못했습니다: {0}",
   "re": "^동기화를\\ 시작하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法启动同步: {0}"
  },
  {
   "en": "Unregistered namespace: {0}",
   "es": "Espacio de nombres no registrado: {0}",
   "ja": "登録されていないネームスペースです: {0}",
   "ko": "등록되지 않은 네임스페이스입니다: {0}",
   "re": "^등록되지\\ 않은\\ 네임스페이스입니다:\\ (.+?)$",
   "zh": "未注册的命名空间: {0}"
  },
  {
   "en": "Directory '{0}' does not exist.",
   "es": "El directorio '{0}' no existe.",
   "ja": "ディレクトリ '{0}' が存在しません。",
   "ko": "디렉터리 '{0}' 이 없습니다.",
   "re": "^디렉터리\\ '(.+?)'\\ 이\\ 없습니다\\.$",
   "zh": "目录 '{0}' 不存在。"
  },
  {
   "en": "Could not read the label file: {0}",
   "es": "No se pudo leer el archivo de etiquetas: {0}",
   "ja": "ラベルファイルを読み取れませんでした: {0}",
   "ko": "라벨 파일을 읽지 못했습니다: {0}",
   "re": "^라벨\\ 파일을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取标签文件: {0}"
  },
  {
   "en": "The labels have no timestamp column '{0}'.",
   "es": "Las etiquetas no tienen la columna de marca de tiempo '{0}'.",
   "ja": "ラベルにタイムスタンプカラム '{0}' がありません。",
   "ko": "라벨에 타임스탬프 컬럼 '{0}' 이 없습니다.",
   "re": "^라벨에\\ 타임스탬프\\ 컬럼\\ '(.+?)'\\ 이\\ 없습니다\\.$",
   "zh": "标签中没有时间戳列 '{0}'。"
  },
  {
   "en": "The labels have no join key for feature view '{0}': {1}",
   "es": "Las etiquetas no tienen la clave de unión de la vista de características '{0}': {1}",
   "ja": "ラベルにフィーチャービュー '{0}' の結合キーがありません: {1}",
   "ko": "라벨에 피처 뷰 '{0}' 의 조인 키가 없습니다: {1}",
   "re": "^라벨에\\ 피처\\ 뷰\\ '(.+?)'\\ 의\\ 조인\\ 키가\\ 없습니다:\\ (.+?)$",
   "zh": "标签中缺少特征视图 '{0}' 的关联键: {1}"
  },
  {
   "en": "Run '{0}' is not running, so it cannot be stopped (currently {1}).",
   "es": "La ejecución '{0}' no está en curso, por lo que no se puede detener (actualmente {1}).",
   "ja": "実行 '{0}' は実行中ではないため停止できません(現在 {1})。",
   "ko": "런 '{0}' 은(는) 실행 중이 아니라 중지할 수 없습니다(현재 {1}).",
   "re": "^런\\ '(.+?)'\\ 은\\(는\\)\\ 실행\\ 중이\\ 아니라\\ 중지할\\ 수\\ 없습니다\\(현재\\ (.+?)\\)\\.$",
   "zh": "运行 '{0}' 未在运行,无法停止(当前 {1})。"
  },
  {
   "en": "Run '{0}' is running, so it cannot be deleted. Stop it first.",
   "es": "La ejecución '{0}' está en curso, por lo que no se puede eliminar. Deténgala primero.",
   "ja": "実行 '{0}' は実行中のため削除できません。先に停止してください。",
   "ko": "런 '{0}' 은(는) 실행 중이라 삭제할 수 없습니다. 먼저 중지하세요.",
   "re": "^런\\ '(.+?)'\\ 은\\(는\\)\\ 실행\\ 중이라\\ 삭제할\\ 수\\ 없습니다\\.\\ 먼저\\ 중지하세요\\.$",
   "zh": "运行 '{0}' 正在运行,无法删除,请先停止。"
  },
  {
   "en": "Cannot delete run '{0}' because other resources reference it.",
   "es": "No se puede eliminar la ejecución '{0}' porque hay recursos que lo referencian.",
   "ja": "実行 '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "런 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^런\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用运行 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Run '{0}' was not found.",
   "es": "No se encontró la ejecución '{0}'.",
   "ja": "実行 '{0}' が見つかりません。",
   "ko": "런 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^런\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到运行 '{0}'。"
  },
  {
   "en": "Runtime '{0}' already exists.",
   "es": "Ya existe el runtime '{0}'.",
   "ja": "ランタイム '{0}' は既に存在します。",
   "ko": "런타임 '{0}' 은(는) 이미 존재합니다.",
   "re": "^런타임\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "运行时 '{0}' 已存在。"
  },
  {
   "en": "Cannot delete runtime '{0}' because model serving references it.",
   "es": "No se puede eliminar el runtime '{0}' porque hay servicios de modelo que lo referencian.",
   "ja": "ランタイム '{0}' を参照しているモデルサービングがあるため削除できません。",
   "ko": "런타임 '{0}' 을(를) 참조하는 모델 서빙이 있어 삭제할 수 없습니다.",
   "re": "^런타임\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 모델\\ 서빙이\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用运行时 '{0}' 的模型服务,无法删除。"
  },
  {
   "en": "Runtime '{0}' was not found.",
   "es": "No se encontró el runtime '{0}'.",
   "ja": "ランタイム '{0}' が見つかりません。",
   "ko": "런타임 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^런타임\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到运行时 '{0}'。"
  },
  {
   "en": "Could not download runtime source {0}@{1}: {2}",
   "es": "No se pudo obtener el origen del runtime {0}@{1}: {2}",
   "ja": "ランタイムソース {0}@{1} を取得できませんでした: {2}",
   "ko": "런타임 소스 {0}@{1} 를 받지 못했습니다: {2}",
   "re": "^런타임\\ 소스\\ (.+?)@(.+?)\\ 를\\ 받지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取运行时源 {0}@{1}: {2}"
  },
  {
   "en": "Runtime error ({0})",
   "es": "Error de runtime ({0})",
   "ja": "ランタイムエラー({0})",
   "ko": "런타임 오류({0})",
   "re": "^런타임\\ 오류\\((.+?)\\)$",
   "zh": "运行时错误({0})"
  },
  {
   "en": "Could not download runtime project repository {0}/{1}@{2}: {3}",
   "es": "No se pudo obtener el repositorio del proyecto de runtime {0}/{1}@{2}: {3}",
   "ja": "ランタイムプロジェクトリポジトリ {0}/{1}@{2} を取得できませんでした: {3}",
   "ko": "런타임 프로젝트 저장소 {0}/{1}@{2} 를 받지 못했습니다: {3}",
   "re": "^런타임\\ 프로젝트\\ 저장소\\ (.+?)/(.+?)@(.+?)\\ 를\\ 받지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取运行时项目仓库 {0}/{1}@{2}: {3}"
  },
  {
   "en": "Could not set a webhook on the runtime project repository — it will not follow automatically when CI finishes: {0}",
   "es": "No se pudo configurar el webhook en el repositorio del proyecto de runtime; no se actualizará automáticamente al terminar el CI: {0}",
   "ja": "ランタイムプロジェクトのリポジトリに webhook を設定できませんでした — CI が終わっても自動で追従しません: {0}",
   "ko": "런타임 프로젝트 저장소에 webhook 을 걸지 못했습니다 — CI 가 끝나도 자동으로 따라가지 않습니다: {0}",
   "re": "^런타임\\ 프로젝트\\ 저장소에\\ webhook\\ 을\\ 걸지\\ 못했습니다\\ —\\ CI\\ 가\\ 끝나도\\ 자동으로\\ 따라가지\\ 않습니다:\\ (.+?)$",
   "zh": "无法在运行时项目仓库上设置 webhook — CI 完成后不会自动跟进: {0}"
  },
  {
   "en": "Could not set a webhook on the runtime project repository — pushes will not be applied automatically: {0}",
   "es": "No se pudo configurar el webhook en el repositorio del proyecto de runtime; los push no se aplicarán automáticamente: {0}",
   "ja": "ランタイムプロジェクトのリポジトリに webhook を設定できませんでした — push が自動で反映されません: {0}",
   "ko": "런타임 프로젝트 저장소에 webhook 을 걸지 못했습니다 — push 가 자동으로 반영되지 않습니다: {0}",
   "re": "^런타임\\ 프로젝트\\ 저장소에\\ webhook\\ 을\\ 걸지\\ 못했습니다\\ —\\ push\\ 가\\ 자동으로\\ 반영되지\\ 않습니다:\\ (.+?)$",
   "zh": "无法在运行时项目仓库上设置 webhook — push 不会自动生效: {0}"
  },
  {
   "en": "Runtime project (dev environment {0}): {1}",
   "es": "Proyecto de runtime (entorno de desarrollo {0}): {1}",
   "ja": "ランタイムプロジェクト(開発環境 {0}): {1}",
   "ko": "런타임 프로젝트(개발환경 {0}): {1}",
   "re": "^런타임\\ 프로젝트\\(개발환경\\ (.+?)\\):\\ (.+?)$",
   "zh": "运行时项目(开发环境 {0}): {1}"
  },
  {
   "en": "The runtime project is too large (limit: {0} files, {1} MB). Do not keep data or model files in the repository.",
   "es": "El proyecto de runtime es demasiado grande (límite: {0} archivos · {1} MB). No guarde archivos de datos ni de modelos en el repositorio.",
   "ja": "ランタイムプロジェクトが大きすぎます(ファイル {0} 個・{1}MB が上限)— データ・モデルファイルはリポジトリに置かないでください。",
   "ko": "런타임 프로젝트가 너무 큽니다(파일 {0}개 · {1}MB 상한) — 데이터 · 모델 파일은 저장소에 두지 마세요.",
   "re": "^런타임\\ 프로젝트가\\ 너무\\ 큽니다\\(파일\\ (.+?)개\\ ·\\ (.+?)MB\\ 상한\\)\\ —\\ 데이터\\ ·\\ 모델\\ 파일은\\ 저장소에\\ 두지\\ 마세요\\.$",
   "zh": "运行时项目过大(上限: {0} 个文件 · {1}MB)— 请勿将数据或模型文件放在仓库中。"
  },
  {
   "en": "Could not read the runtime project: {0}",
   "es": "No se pudo leer el proyecto de runtime: {0}",
   "ja": "ランタイムプロジェクトを読み取れませんでした: {0}",
   "ko": "런타임 프로젝트를 읽지 못했습니다: {0}",
   "re": "^런타임\\ 프로젝트를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取运行时项目: {0}"
  },
  {
   "en": "The {0} path in the recipe is invalid.",
   "es": "La ruta {0} de la receta no es válida.",
   "ja": "レシピの {0} パスが正しくありません。",
   "ko": "레시피의 {0} 경로가 올바르지 않습니다.",
   "re": "^레시피의\\ (.+?)\\ 경로가\\ 올바르지\\ 않습니다\\.$",
   "zh": "配方中的 {0} 路径无效。"
  },
  {
   "en": "Log store (OpenSearch) query failed: {0}",
   "es": "Error al consultar el almacén de registros (OpenSearch): {0}",
   "ja": "ログストア(OpenSearch)の照会に失敗しました: {0}",
   "ko": "로그 저장소(OpenSearch) 조회 실패: {0}",
   "re": "^로그\\ 저장소\\(OpenSearch\\)\\ 조회\\ 실패:\\ (.+?)$",
   "zh": "日志存储(OpenSearch)查询失败: {0}"
  },
  {
   "en": "Could not retrieve logs ({0}).",
   "es": "No se pudieron obtener los registros ({0}).",
   "ja": "ログを取得できませんでした({0})。",
   "ko": "로그를 가져오지 못했습니다({0}).",
   "re": "^로그를\\ 가져오지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "无法获取日志({0})。"
  },
  {
   "en": "Could not retrieve logs: {0}",
   "es": "No se pudieron obtener los registros: {0}",
   "ja": "ログを取得できませんでした: {0}",
   "ko": "로그를 가져오지 못했습니다: {0}",
   "re": "^로그를\\ 가져오지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取日志: {0}"
  },
  {
   "en": "Too many failed login attempts have temporarily locked you out. Please try again in {0} minutes.",
   "es": "Se ha bloqueado temporalmente por demasiados intentos de inicio de sesión fallidos. Inténtelo de nuevo dentro de {0} minutos.",
   "ja": "ログインの失敗が多すぎるため、一時的にロックされました。{0} 分後にもう一度お試しください。",
   "ko": "로그인 실패가 많아 잠시 잠겼습니다. {0}분 뒤 다시 시도해 주세요.",
   "re": "^로그인\\ 실패가\\ 많아\\ 잠시\\ 잠겼습니다\\.\\ (.+?)분\\ 뒤\\ 다시\\ 시도해\\ 주세요\\.$",
   "zh": "登录失败次数过多,已被暂时锁定。请 {0} 分钟后重试。"
  },
  {
   "en": "Could not roll back: {0}",
   "es": "No se pudo revertir: {0}",
   "ja": "ロールバックできませんでした: {0}",
   "ko": "롤백하지 못했습니다: {0}",
   "re": "^롤백하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法回滚: {0}"
  },
  {
   "en": "Resource '{0}' was not found.",
   "es": "No se encontró el recurso '{0}'.",
   "ja": "リソース '{0}' が見つかりません。",
   "ko": "리소스 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^리소스\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到资源 '{0}'。"
  },
  {
   "en": "Resource quota '{0}' was not found.",
   "es": "No se encontró la cuota de recursos '{0}'.",
   "ja": "リソースクォータ '{0}' が見つかりません。",
   "ko": "리소스 쿼터 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^리소스\\ 쿼터\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到资源配额 '{0}'。"
  },
  {
   "en": "Resource type '{0}' is not in the ResourceType settings.",
   "es": "El tipo de recurso '{0}' no está en la configuración de ResourceType.",
   "ja": "リソースタイプ '{0}' は ResourceType 設定にありません。",
   "ko": "리소스 타입 '{0}' 은(는) ResourceType 설정에 없습니다.",
   "re": "^리소스\\ 타입\\ '(.+?)'\\ 은\\(는\\)\\ ResourceType\\ 설정에\\ 없습니다\\.$",
   "zh": "资源类型 '{0}' 不在 ResourceType 设置中。"
  },
  {
   "en": "Resource type '{0}' is not in the ResourceType settings. Available types: {1}",
   "es": "El tipo de recurso '{0}' no está en la configuración de ResourceType. Tipos disponibles: {1}",
   "ja": "リソースタイプ '{0}' は ResourceType 設定にありません。使用可能なタイプ: {1}",
   "ko": "리소스 타입 '{0}' 은(는) ResourceType 설정에 없습니다. 사용 가능한 타입: {1}",
   "re": "^리소스\\ 타입\\ '(.+?)'\\ 은\\(는\\)\\ ResourceType\\ 설정에\\ 없습니다\\.\\ 사용\\ 가능한\\ 타입:\\ (.+?)$",
   "zh": "资源类型 '{0}' 不在 ResourceType 设置中。可用类型: {1}"
  },
  {
   "en": "The unit of resource type '{0}' must be '{1}'.",
   "es": "La unidad del tipo de recurso '{0}' debe ser '{1}'.",
   "ja": "リソースタイプ '{0}' の単位は '{1}' である必要があります。",
   "ko": "리소스 타입 '{0}' 의 단위는 '{1}' 여야 합니다.",
   "re": "^리소스\\ 타입\\ '(.+?)'\\ 의\\ 단위는\\ '(.+?)'\\ 여야\\ 합니다\\.$",
   "zh": "资源类型 '{0}' 的单位必须为 '{1}'。"
  },
  {
   "en": "Failed to patch the master Secret, so the value was not changed: {0}",
   "es": "Error al aplicar patch al Secret maestro, por lo que no se cambió el valor: {0}",
   "ja": "マスター Secret の patch に失敗したため、値は変更されていません: {0}",
   "ko": "마스터 Secret patch 에 실패해 값을 변경하지 않았습니다: {0}",
   "re": "^마스터\\ Secret\\ patch\\ 에\\ 실패해\\ 값을\\ 변경하지\\ 않았습니다:\\ (.+?)$",
   "zh": "主 Secret patch 失败,未更改该值: {0}"
  },
  {
   "en": "Cannot connect to master cluster '{0}', so the value was not changed.",
   "es": "No se puede conectar con el clúster maestro '{0}', por lo que no se cambió el valor.",
   "ja": "マスタークラスター '{0}' に接続できないため、値は変更されていません。",
   "ko": "마스터 클러스터 '{0}' 에 접속할 수 없어 값을 변경하지 않았습니다.",
   "re": "^마스터\\ 클러스터\\ '(.+?)'\\ 에\\ 접속할\\ 수\\ 없어\\ 값을\\ 변경하지\\ 않았습니다\\.$",
   "zh": "无法连接到主集群 '{0}',未更改该值。"
  },
  {
   "en": "Mount path {0} overlaps with the working folder or a system path ({1}). Use a path like /mnt/<name>.",
   "es": "La ruta de montaje {0} se solapa con la carpeta de trabajo o una ruta del sistema ({1}). Use una ruta como /mnt/<nombre>.",
   "ja": "マウントパス {0} は作業フォルダー・システムパス({1})と重複しています — /mnt/<名前> のようにしてください。",
   "ko": "마운트 경로 {0} 는 작업 폴더·시스템 경로({1})와 겹칩니다 — /mnt/<이름> 처럼 쓰세요.",
   "re": "^마운트\\ 경로\\ (.+?)\\ 는\\ 작업\\ 폴더·시스템\\ 경로\\((.+?)\\)와\\ 겹칩니다\\ —\\ /mnt/<이름>\\ 처럼\\ 쓰세요\\.$",
   "zh": "挂载路径 {0} 与工作文件夹或系统路径({1})冲突 — 请使用类似 /mnt/<名称> 的路径。"
  },
  {
   "en": "Another volume is already at mount path {0}.",
   "es": "Ya hay otro volumen en la ruta de montaje {0}.",
   "ja": "マウントパス {0} には既に別のボリュームがあります。",
   "ko": "마운트 경로 {0} 에 이미 다른 볼륨이 있습니다.",
   "re": "^마운트\\ 경로\\ (.+?)\\ 에\\ 이미\\ 다른\\ 볼륨이\\ 있습니다\\.$",
   "zh": "挂载路径 {0} 上已有其他卷。"
  },
  {
   "en": "Mount paths overlap each other: {0}",
   "es": "Las rutas de montaje se solapan entre sí: {0}",
   "ja": "マウントパスが互いに重複しています: {0}",
   "ko": "마운트 경로가 서로 겹칩니다: {0}",
   "re": "^마운트\\ 경로가\\ 서로\\ 겹칩니다:\\ (.+?)$",
   "zh": "挂载路径相互冲突: {0}"
  },
  {
   "en": "Could not find the created client ({0})",
   "es": "No se encontró el cliente creado ({0})",
   "ja": "作成したクライアントが見つかりませんでした({0})",
   "ko": "만든 클라이언트를 찾지 못했습니다({0})",
   "re": "^만든\\ 클라이언트를\\ 찾지\\ 못했습니다\\((.+?)\\)$",
   "zh": "未找到已创建的客户端({0})"
  },
  {
   "en": "Updated {0} manifest file(s)",
   "es": "{0} archivo(s) de manifiesto actualizados",
   "ja": "マニフェスト {0} 件のファイルを更新",
   "ko": "매니페스트 {0}개 파일 갱신",
   "re": "^매니페스트\\ (.+?)개\\ 파일\\ 갱신$",
   "zh": "已更新 {0} 个清单文件"
  },
  {
   "en": "Menu item '{0}' was not found.",
   "es": "No se encontró el elemento de menú '{0}'.",
   "ja": "メニュー項目 '{0}' が見つかりません。",
   "ko": "메뉴 항목 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^메뉴\\ 항목\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到菜单项 '{0}'。"
  },
  {
   "en": "Message '{0}' was not found.",
   "es": "No se encontró el mensaje '{0}'.",
   "ja": "メッセージ '{0}' が見つかりません。",
   "ko": "메시지 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^메시지\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到消息 '{0}'。"
  },
  {
   "en": "A message can have up to {0} attachments.",
   "es": "Un mensaje puede tener hasta {0} archivos adjuntos.",
   "ja": "1つのメッセージに添付できるのは {0} 個までです。",
   "ko": "메시지 하나에 첨부는 {0}개까지입니다.",
   "re": "^메시지\\ 하나에\\ 첨부는\\ (.+?)개까지입니다\\.$",
   "zh": "每条消息最多可添加 {0} 个附件。"
  },
  {
   "en": "Model '{0}' version '{1}' is at promotion stage '{2}', so it cannot be attached to '{3}' serving (required: {4} or higher). Promote it in the model registry first.",
   "es": "La versión '{1}' del modelo '{0}' está en la etapa de promoción '{2}', por lo que no se puede conectar al servicio '{3}' (requerido: {4} o superior). Promuévala primero en el registro de modelos.",
   "ja": "モデル '{0}' のバージョン '{1}' の昇格ステージが '{2}' のため、'{3}' サービングに接続できません(必要: {4} 以上)。先にモデルレジストリで昇格してください。",
   "ko": "모델 '{0}' 버전 '{1}' 의 승격 단계가 '{2}' 라 '{3}' 서빙에 연결할 수 없습니다(필요: {4} 이상). 모델 레지스트리에서 먼저 승격하세요.",
   "re": "^모델\\ '(.+?)'\\ 버전\\ '(.+?)'\\ 의\\ 승격\\ 단계가\\ '(.+?)'\\ 라\\ '(.+?)'\\ 서빙에\\ 연결할\\ 수\\ 없습니다\\(필요:\\ (.+?)\\ 이상\\)\\.\\ 모델\\ 레지스트리에서\\ 먼저\\ 승격하세요\\.$",
   "zh": "模型 '{0}' 的版本 '{1}' 当前晋升阶段为 '{2}',无法关联到 '{3}' 服务(需要: {4} 及以上)。请先在模型注册表中晋升。"
  },
  {
   "en": "Model '{0}' has no version '{1}'.",
   "es": "El modelo '{0}' no tiene la versión '{1}'.",
   "ja": "モデル '{0}' にバージョン '{1}' がありません。",
   "ko": "모델 '{0}' 에 버전 '{1}' 이(가) 없습니다.",
   "re": "^모델\\ '(.+?)'\\ 에\\ 버전\\ '(.+?)'\\ 이\\(가\\)\\ 없습니다\\.$",
   "zh": "模型 '{0}' 没有版本 '{1}'。"
  },
  {
   "en": "Model '{0}' was not found.",
   "es": "No se encontró el modelo '{0}'.",
   "ja": "モデル '{0}' が見つかりません。",
   "ko": "모델 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^모델\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到模型 '{0}'。"
  },
  {
   "en": "Model '{0}' has been registered more than once.",
   "es": "El modelo '{0}' se ha registrado más de una vez.",
   "ja": "モデル '{0}' が重複して登録されています。",
   "ko": "모델 '{0}' 이(가) 중복 등록되었습니다.",
   "re": "^모델\\ '(.+?)'\\ 이\\(가\\)\\ 중복\\ 등록되었습니다\\.$",
   "zh": "模型 '{0}' 被重复注册。"
  },
  {
   "en": "The model registry cannot be queried, so the promotion stage could not be verified. Only verified versions can be attached to '{0}' serving.",
   "es": "No se puede consultar el registro de modelos, por lo que no se pudo verificar la etapa de promoción. Solo se pueden conectar versiones verificadas al servicio '{0}'.",
   "ja": "モデルレジストリを照会できないため、昇格ステージを検証できませんでした。'{0}' サービングには検証済みのバージョンのみ接続できます。",
   "ko": "모델 레지스트리를 조회할 수 없어 승격 단계를 검증하지 못했습니다. '{0}' 서빙에는 검증된 버전만 연결할 수 있습니다.",
   "re": "^모델\\ 레지스트리를\\ 조회할\\ 수\\ 없어\\ 승격\\ 단계를\\ 검증하지\\ 못했습니다\\.\\ '(.+?)'\\ 서빙에는\\ 검증된\\ 버전만\\ 연결할\\ 수\\ 있습니다\\.$",
   "zh": "无法查询模型注册表,因此无法验证晋升阶段。'{0}' 服务只能关联已验证的版本。"
  },
  {
   "en": "Cannot connect to model serving '{0}': {1}",
   "es": "No se puede conectar con el servicio de modelo '{0}': {1}",
   "ja": "モデルサービング '{0}' に接続できません: {1}",
   "ko": "모델서빙 '{0}' 에 연결할 수 없습니다: {1}",
   "re": "^모델서빙\\ '(.+?)'\\ 에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到模型服务 '{0}': {1}"
  },
  {
   "en": "Model serving '{0}' was not found.",
   "es": "No se encontró el servicio de modelo '{0}'.",
   "ja": "モデルサービング '{0}' が見つかりません。",
   "ko": "모델서빙 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^모델서빙\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到模型服务 '{0}'。"
  },
  {
   "en": "Cannot parse the response from model serving '{0}': {1}",
   "es": "No se puede interpretar la respuesta del servicio de modelo '{0}': {1}",
   "ja": "モデルサービング '{0}' の応答を解釈できません: {1}",
   "ko": "모델서빙 '{0}' 응답을 해석할 수 없습니다: {1}",
   "re": "^모델서빙\\ '(.+?)'\\ 응답을\\ 해석할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法解析模型服务 '{0}' 的响应: {1}"
  },
  {
   "en": "The response from model serving '{0}' was cut off midway.",
   "es": "La respuesta del servicio de modelo '{0}' se interrumpió a mitad de camino.",
   "ja": "モデルサービング '{0}' の応答が途中で切断されました。",
   "ko": "모델서빙 '{0}' 응답이 중간에 끊겼습니다.",
   "re": "^모델서빙\\ '(.+?)'\\ 응답이\\ 중간에\\ 끊겼습니다\\.$",
   "zh": "模型服务 '{0}' 的响应中途中断。"
  },
  {
   "en": "Model serving '{0}' did not return a response body.",
   "es": "El servicio de modelo '{0}' no devolvió un cuerpo de respuesta.",
   "ja": "モデルサービング '{0}' が応答本文を返しませんでした。",
   "ko": "모델서빙 '{0}' 이(가) 응답 본문을 돌려주지 않았습니다.",
   "re": "^모델서빙\\ '(.+?)'\\ 이\\(가\\)\\ 응답\\ 본문을\\ 돌려주지\\ 않았습니다\\.$",
   "zh": "模型服务 '{0}' 未返回响应正文。"
  },
  {
   "en": "Cannot {1} because the model is in '{0}' state.",
   "es": "No se puede {1} porque el modelo está en estado '{0}'.",
   "ja": "モデルが '{0}' 状態のため {1} できません。",
   "ko": "모델이 '{0}' 상태라 {1}할 수 없습니다.",
   "re": "^모델이\\ '(.+?)'\\ 상태라\\ (.+?)할\\ 수\\ 없습니다\\.$",
   "zh": "模型处于 '{0}' 状态,无法{1}。"
  },
  {
   "en": "Cannot delete the version because the model is in '{0}' state.",
   "es": "No se puede eliminar la versión porque el modelo está en estado '{0}'.",
   "ja": "モデルが '{0}' 状態のためバージョンを削除できません。",
   "ko": "모델이 '{0}' 상태라 버전을 삭제할 수 없습니다.",
   "re": "^모델이\\ '(.+?)'\\ 상태라\\ 버전을\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "模型处于 '{0}' 状态,无法删除版本。"
  },
  {
   "en": "List lookup failed: {0}",
   "es": "Error al consultar la lista: {0}",
   "ja": "一覧の取得に失敗しました: {0}",
   "ko": "목록 조회 실패: {0}",
   "re": "^목록\\ 조회\\ 실패:\\ (.+?)$",
   "zh": "列表查询失败: {0}"
  },
  {
   "en": "Document '{0}' has no archived original file.",
   "es": "El documento '{0}' no tiene archivo original almacenado.",
   "ja": "ドキュメント '{0}' には保管された原本ファイルがありません。",
   "ko": "문서 '{0}' 에는 보관된 원문 파일이 없습니다.",
   "re": "^문서\\ '(.+?)'\\ 에는\\ 보관된\\ 원문\\ 파일이\\ 없습니다\\.$",
   "zh": "文档 '{0}' 没有已保存的原始文件。"
  },
  {
   "en": "A single string cannot exceed {0} characters.",
   "es": "Una cadena no puede superar los {0} caracteres.",
   "ja": "文字列1つは {0} 文字を超えられません。",
   "ko": "문자열 하나는 {0}자를 넘을 수 없습니다.",
   "re": "^문자열\\ 하나는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "单个字符串不能超过 {0} 个字符。"
  },
  {
   "en": "This setting cannot be changed: {0}",
   "es": "Esta configuración no se puede modificar: {0}",
   "ja": "変更できない設定です: {0}",
   "ko": "바꿀 수 없는 설정입니다: {0}",
   "re": "^바꿀\\ 수\\ 없는\\ 설정입니다:\\ (.+?)$",
   "zh": "该设置无法修改: {0}"
  },
  {
   "en": "Nothing to change. Send at least one of {0}.",
   "es": "No hay nada que cambiar. Envíe al menos uno de {0}.",
   "ja": "変更する項目がありません — {0} のうち 1 つ以上を送信してください。",
   "ko": "바꿀 항목이 없습니다 — {0} 중 하나 이상을 보내세요.",
   "re": "^바꿀\\ 항목이\\ 없습니다\\ —\\ (.+?)\\ 중\\ 하나\\ 이상을\\ 보내세요\\.$",
   "zh": "没有要修改的项目 — 请至少发送 {0} 中的一项。"
  },
  {
   "en": "Could not find the export approval form ('{0}') or approval line ('{1}'). Run the in-silico addon seed or provide approvalFormId/approvalLineId.",
   "es": "No se encontraron el formulario de aprobación de exportación ('{0}') ni la línea de aprobación ('{1}'). Ejecute el seed del addon in-silico o proporcione approvalFormId/approvalLineId.",
   "ja": "持ち出し承認フォーム('{0}')・承認ライン('{1}')が見つかりません — インシリコ addon シードを実行するか、approvalFormId/approvalLineId を指定してください。",
   "ko": "반출 결재 양식('{0}')·결재선('{1}')을 찾지 못했습니다 — 인실리코 addon 시드를 돌리거나 approvalFormId/approvalLineId 를 주세요.",
   "re": "^반출\\ 결재\\ 양식\\('(.+?)'\\)·결재선\\('(.+?)'\\)을\\ 찾지\\ 못했습니다\\ —\\ 인실리코\\ addon\\ 시드를\\ 돌리거나\\ approvalFormId/approvalLineId\\ 를\\ 주세요\\.$",
   "zh": "未找到导出审批表单('{0}')和审批流程('{1}')— 请运行 in-silico addon 种子数据,或提供 approvalFormId/approvalLineId。"
  },
  {
   "en": "The export request has no {0}.",
   "es": "La solicitud de exportación no tiene {0}.",
   "ja": "持ち出しリクエストに {0} がありません。",
   "ko": "반출 요청에 {0} 가 없습니다.",
   "re": "^반출\\ 요청에\\ (.+?)\\ 가\\ 없습니다\\.$",
   "zh": "导出请求中没有 {0}。"
  },
  {
   "en": "Cannot download because the export request is in {0} state",
   "es": "No se puede descargar porque la solicitud de exportación está en estado {0}",
   "ja": "持ち出しリクエストが {0} 状態のためダウンロードできません",
   "ko": "반출 요청이 {0} 상태라 다운로드할 수 없습니다",
   "re": "^반출\\ 요청이\\ (.+?)\\ 상태라\\ 다운로드할\\ 수\\ 없습니다$",
   "zh": "导出请求处于 {0} 状态,无法下载"
  },
  {
   "en": "Could not create the batch runner: {0}",
   "es": "No se pudo crear el ejecutor por lotes: {0}",
   "ja": "バッチランナーを作成できませんでした: {0}",
   "ko": "배치 실행기를 만들지 못했습니다: {0}",
   "re": "^배치\\ 실행기를\\ 만들지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法创建批处理执行器: {0}"
  },
  {
   "en": "Could not delete batch resources: {0}",
   "es": "No se pudieron eliminar los recursos por lotes: {0}",
   "ja": "バッチリソースを削除できませんでした: {0}",
   "ko": "배치 자원을 지우지 못했습니다: {0}",
   "re": "^배치\\ 자원을\\ 지우지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法清除批处理资源: {0}"
  },
  {
   "en": "Batch job '{0}' was not found.",
   "es": "No se encontró el trabajo por lotes '{0}'.",
   "ja": "バッチジョブ '{0}' が見つかりません。",
   "ko": "배치 작업 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^배치\\ 작업\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到批处理作业 '{0}'。"
  },
  {
   "en": "Batch job {0} does not exist.",
   "es": "El trabajo por lotes {0} no existe.",
   "ja": "バッチジョブ {0} がありません。",
   "ko": "배치 작업 {0} 이(가) 없습니다.",
   "re": "^배치\\ 작업\\ (.+?)\\ 이\\(가\\)\\ 없습니다\\.$",
   "zh": "批处理作业 {0} 不存在。"
  },
  {
   "en": "The placement is outside the grid ({0}×{1}) range.",
   "es": "La posición queda fuera del rango del grid ({0}×{1}).",
   "ja": "配置が grid({0}×{1})の範囲外です。",
   "ko": "배치가 grid({0}×{1}) 범위를 벗어납니다.",
   "re": "^배치가\\ grid\\((.+?)×(.+?)\\)\\ 범위를\\ 벗어납니다\\.$",
   "zh": "布局超出 grid({0}×{1})范围。"
  },
  {
   "en": "The placement overlaps an existing widget ({0}).",
   "es": "La posición se solapa con un widget existente ({0}).",
   "ja": "配置が既存のウィジェット({0})と重複しています。",
   "ko": "배치가 기존 위젯({0})과 겹칩니다.",
   "re": "^배치가\\ 기존\\ 위젯\\((.+?)\\)과\\ 겹칩니다\\.$",
   "zh": "布局与现有小部件({0})重叠。"
  },
  {
   "en": "Could not save the layout: {0}",
   "es": "No se pudo guardar el diseño: {0}",
   "ja": "配置を保存できませんでした: {0}",
   "ko": "배치를 저장하지 못했습니다: {0}",
   "re": "^배치를\\ 저장하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法保存布局: {0}"
  },
  {
   "en": "Deployment '{0}' is not a target (direct real deployment) or does not exist.",
   "es": "El despliegue '{0}' no es un destino (despliegue real directo) o no existe.",
   "ja": "デプロイ '{0}' は対象(直接の実デプロイ)ではないか、存在しません。",
   "ko": "배포 '{0}' 은(는) 대상(직접 실제 배포)이 아니거나 없습니다.",
   "re": "^배포\\ '(.+?)'\\ 은\\(는\\)\\ 대상\\(직접\\ 실제\\ 배포\\)이\\ 아니거나\\ 없습니다\\.$",
   "zh": "部署 '{0}' 不是目标(直接实际部署)或不存在。"
  },
  {
   "en": "Deployment '{0}' is not a template, so it cannot be cloned.",
   "es": "El despliegue '{0}' no es una plantilla, por lo que no se puede clonar.",
   "ja": "デプロイ '{0}' はテンプレートではないため複製できません。",
   "ko": "배포 '{0}' 은(는) 템플릿이 아니라 복제할 수 없습니다.",
   "re": "^배포\\ '(.+?)'\\ 은\\(는\\)\\ 템플릿이\\ 아니라\\ 복제할\\ 수\\ 없습니다\\.$",
   "zh": "部署 '{0}' 不是模板,无法克隆。"
  },
  {
   "en": "Deployment '{0}' was not found.",
   "es": "No se encontró el despliegue '{0}'.",
   "ja": "デプロイ '{0}' が見つかりません。",
   "ko": "배포 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^배포\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到部署 '{0}'。"
  },
  {
   "en": "Deployment management env: {0} ({1})",
   "es": "Variables env de gestión de despliegues: {0} ({1})",
   "ja": "デプロイ管理 env {0} 件({1})",
   "ko": "배포 관리 env {0}개({1})",
   "re": "^배포\\ 관리\\ env\\ (.+?)개\\((.+?)\\)$",
   "zh": "部署管理 env {0} 个({1})"
  },
  {
   "en": "Deployment management service call failed ({0}){1}",
   "es": "Error al llamar al servicio de gestión de despliegues ({0}){1}",
   "ja": "デプロイ管理サービスの呼び出しに失敗しました({0}){1}",
   "ko": "배포 관리 서비스 호출에 실패했습니다({0}){1}",
   "re": "^배포\\ 관리\\ 서비스\\ 호출에\\ 실패했습니다\\((.+?)\\)(.+?)$",
   "zh": "调用部署管理服务失败({0}){1}"
  },
  {
   "en": "Deployment history '{0}' was not found.",
   "es": "No se encontró el historial de despliegue '{0}'.",
   "ja": "デプロイ履歴 '{0}' が見つかりません。",
   "ko": "배포 이력 '{0}' 을 찾을 수 없습니다.",
   "re": "^배포\\ 이력\\ '(.+?)'\\ 을\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到部署历史 '{0}'。"
  },
  {
   "en": "Could not connect to the deployment cluster API: {0}",
   "es": "No se pudo conectar con la API del clúster de despliegue: {0}",
   "ja": "デプロイクラスター API に接続できませんでした: {0}",
   "ko": "배포 클러스터 API 에 연결하지 못했습니다: {0}",
   "re": "^배포\\ 클러스터\\ API\\ 에\\ 연결하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法连接到部署集群 API: {0}"
  },
  {
   "en": "Could not read the deployment cluster information: {0}",
   "es": "No se pudo leer la información del clúster de despliegue: {0}",
   "ja": "デプロイクラスター情報を読み取れませんでした: {0}",
   "ko": "배포 클러스터 정보를 읽지 못했습니다: {0}",
   "re": "^배포\\ 클러스터\\ 정보를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取部署集群信息: {0}"
  },
  {
   "en": "Could not take down the deployment: {0}",
   "es": "No se pudo retirar el despliegue: {0}",
   "ja": "デプロイを停止できませんでした: {0}",
   "ko": "배포를 내리지 못했습니다: {0}",
   "re": "^배포를\\ 내리지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法下线部署: {0}"
  },
  {
   "en": "Only the user who ran the deployment or an admin ('{0}' permission) can change it.",
   "es": "Solo el usuario que ejecutó el despliegue o un administrador (permiso '{0}') puede modificarlo.",
   "ja": "デプロイを実行したユーザーまたは管理者('{0}' 権限)のみ変更できます。",
   "ko": "배포를 실행한 사용자나 관리자('{0}' 권한)만 변경할 수 있습니다.",
   "re": "^배포를\\ 실행한\\ 사용자나\\ 관리자\\('(.+?)'\\ 권한\\)만\\ 변경할\\ 수\\ 있습니다\\.$",
   "zh": "仅执行部署的用户或管理员(拥有 '{0}' 权限)可以修改。"
  },
  {
   "en": "Could not apply the deployment: {0}",
   "es": "No se pudo aplicar el despliegue: {0}",
   "ja": "デプロイを適用できませんでした: {0}",
   "ko": "배포를 적용하지 못했습니다: {0}",
   "re": "^배포를\\ 적용하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法应用部署: {0}"
  },
  {
   "en": "Could not delete the deployment: {0}",
   "es": "No se pudo eliminar el despliegue: {0}",
   "ja": "デプロイを削除できませんでした: {0}",
   "ko": "배포를 지우지 못했습니다: {0}",
   "re": "^배포를\\ 지우지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法删除部署: {0}"
  },
  {
   "en": "Resource kind cannot be deployed: {0} (only namespaced resources: {1})",
   "es": "Tipo de recurso no desplegable: {0} (solo recursos con ámbito de espacio de nombres: {1})",
   "ja": "デプロイできないリソース種別です: {0}(ネームスペース範囲のリソースのみ — {1})",
   "ko": "배포할 수 없는 리소스 종류입니다: {0} (네임스페이스 범위 리소스만 — {1})",
   "re": "^배포할\\ 수\\ 없는\\ 리소스\\ 종류입니다:\\ (.+?)\\ \\(네임스페이스\\ 범위\\ 리소스만\\ —\\ (.+?)\\)$",
   "zh": "不可部署的资源类型: {0}(仅限命名空间范围资源 — {1})"
  },
  {
   "en": "Version '{0}' was not found.",
   "es": "No se encontró la versión '{0}'.",
   "ja": "バージョン '{0}' が見つかりません。",
   "ko": "버전 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^버전\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到版本 '{0}'。"
  },
  {
   "en": "Version '{0}' is duplicated in the request.",
   "es": "La versión '{0}' está duplicada en la solicitud.",
   "ja": "バージョン '{0}' がリクエスト内で重複しています。",
   "ko": "버전 '{0}' 이(가) 요청 안에서 중복됩니다.",
   "re": "^버전\\ '(.+?)'\\ 이\\(가\\)\\ 요청\\ 안에서\\ 중복됩니다\\.$",
   "zh": "版本 '{0}' 在请求中重复。"
  },
  {
   "en": "Version v{0} has no storage location.",
   "es": "La versión v{0} no tiene ubicación de almacenamiento.",
   "ja": "バージョン v{0} の保存先がありません。",
   "ko": "버전 v{0} 의 저장 위치가 없습니다.",
   "re": "^버전\\ v(.+?)\\ 의\\ 저장\\ 위치가\\ 없습니다\\.$",
   "zh": "版本 v{0} 没有存储位置。"
  },
  {
   "en": "Version {0} has no synthetic user {1}.",
   "es": "La versión {0} no tiene el usuario sintético {1}.",
   "ja": "バージョン {0} に合成ユーザー {1} がありません。",
   "ko": "버전 {0} 에 합성사용자 {1} 가 없습니다.",
   "re": "^버전\\ (.+?)\\ 에\\ 합성사용자\\ (.+?)\\ 가\\ 없습니다\\.$",
   "zh": "版本 {0} 中没有合成用户 {1}。"
  },
  {
   "en": "Version {0} has no storage location.",
   "es": "La versión {0} no tiene ubicación de almacenamiento.",
   "ja": "バージョン {0} の保存先がありません。",
   "ko": "버전 {0} 의 저장 위치가 없습니다.",
   "re": "^버전\\ (.+?)\\ 의\\ 저장\\ 위치가\\ 없습니다\\.$",
   "zh": "版本 {0} 没有存储位置。"
  },
  {
   "en": "This file is referenced by version {0}. Overwriting it will change that version's content. To overwrite it anyway, pass force=true.",
   "es": "Este archivo es el que referencia la versión {0}; si lo sobrescribe, cambiará el contenido de esa versión. Para sobrescribirlo de todos modos, indique force=true.",
   "ja": "バージョン {0} が指しているファイルです — 上書きするとそのバージョンの内容が変わります。本当に上書きする場合は force=true を指定してください。",
   "ko": "버전 {0} 이(가) 가리키는 파일입니다 — 덮어쓰면 그 버전의 내용이 바뀝니다. 정말 덮어쓰려면 force=true 를 주세요.",
   "re": "^버전\\ (.+?)\\ 이\\(가\\)\\ 가리키는\\ 파일입니다\\ —\\ 덮어쓰면\\ 그\\ 버전의\\ 내용이\\ 바뀝니다\\.\\ 정말\\ 덮어쓰려면\\ force=true\\ 를\\ 주세요\\.$",
   "zh": "该文件被版本 {0} 引用 — 覆盖会改变该版本的内容。若确实要覆盖,请传入 force=true。"
  },
  {
   "en": "This file is referenced by version {0}. Deleting it will make that version unrecoverable. To delete it anyway, pass force=true.",
   "es": "Este archivo es el que referencia la versión {0}; si lo elimina, no podrá restaurar esa versión. Para eliminarlo de todos modos, indique force=true.",
   "ja": "バージョン {0} が指しているファイルです — 削除するとそのバージョンを復元できなくなります。本当に削除する場合は force=true を指定してください。",
   "ko": "버전 {0} 이(가) 가리키는 파일입니다 — 지우면 그 버전을 되살릴 수 없습니다. 정말 지우려면 force=true 를 주세요.",
   "re": "^버전\\ (.+?)\\ 이\\(가\\)\\ 가리키는\\ 파일입니다\\ —\\ 지우면\\ 그\\ 버전을\\ 되살릴\\ 수\\ 없습니다\\.\\ 정말\\ 지우려면\\ force=true\\ 를\\ 주세요\\.$",
   "zh": "该文件被版本 {0} 引用 — 删除后将无法恢复该版本。若确实要删除,请传入 force=true。"
  },
  {
   "en": "Bucket lookup failed: {0}",
   "es": "Error al consultar el bucket: {0}",
   "ja": "バケットの取得に失敗しました: {0}",
   "ko": "버킷 조회 실패: {0}",
   "re": "^버킷\\ 조회\\ 실패:\\ (.+?)$",
   "zh": "存储桶查询失败: {0}"
  },
  {
   "en": "Could not connect to the bucket: {0}",
   "es": "No se pudo conectar con el bucket: {0}",
   "ja": "バケットに接続できませんでした: {0}",
   "ko": "버킷에 접속하지 못했습니다: {0}",
   "re": "^버킷에\\ 접속하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法连接到存储桶: {0}"
  },
  {
   "en": "Bucket not found: {0}",
   "es": "No se encontró el bucket: {0}",
   "ja": "バケットが見つかりません: {0}",
   "ko": "버킷을 찾을 수 없습니다: {0}",
   "re": "^버킷을\\ 찾을\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "未找到存储桶: {0}"
  },
  {
   "en": "Cannot query the vector store: {0}",
   "es": "No se puede consultar el almacén de vectores: {0}",
   "ja": "ベクトルストアを照会できません: {0}",
   "ko": "벡터 저장소를 조회할 수 없습니다: {0}",
   "re": "^벡터\\ 저장소를\\ 조회할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法查询向量存储: {0}"
  },
  {
   "en": "Benchmark '{0}' was not found.",
   "es": "No se encontró el benchmark '{0}'.",
   "ja": "ベンチマーク '{0}' が見つかりません。",
   "ko": "벤치마크 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^벤치마크\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到基准测试 '{0}'。"
  },
  {
   "en": "Cannot promote because the benchmark results could not be verified: {0}",
   "es": "No se puede promover porque no se pudieron verificar los resultados del benchmark: {0}",
   "ja": "ベンチマーク結果を確認できないため昇格できません: {0}",
   "ko": "벤치마크 결과를 확인할 수 없어 승격할 수 없습니다: {0}",
   "re": "^벤치마크\\ 결과를\\ 확인할\\ 수\\ 없어\\ 승격할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法确认基准测试结果,因此无法晋升: {0}"
  },
  {
   "en": "Cannot delete benchmark definition '{0}' because other resources reference it.",
   "es": "No se puede eliminar la definición de benchmark '{0}' porque hay recursos que lo referencian.",
   "ja": "ベンチマーク定義 '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "벤치마크 정의 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^벤치마크\\ 정의\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用基准测试定义 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Benchmark definition '{0}' was not found.",
   "es": "No se encontró la definición de benchmark '{0}'.",
   "ja": "ベンチマーク定義 '{0}' が見つかりません。",
   "ko": "벤치마크 정의 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^벤치마크\\ 정의\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到基准测试定义 '{0}'。"
  },
  {
   "en": "Could not apply the change to the deployment repository: {0}",
   "es": "No se pudo aplicar el cambio al repositorio de despliegue: {0}",
   "ja": "変更をデプロイリポジトリに反映できませんでした: {0}",
   "ko": "변경을 배포 저장소에 반영하지 못했습니다: {0}",
   "re": "^변경을\\ 배포\\ 저장소에\\ 반영하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法将更改应用到部署仓库: {0}"
  },
  {
   "en": "Transformation SQL execution failed: {0}",
   "es": "Error al ejecutar el SQL de transformación: {0}",
   "ja": "変換 SQL の実行に失敗しました: {0}",
   "ko": "변환 SQL 실행 실패: {0}",
   "re": "^변환\\ SQL\\ 실행\\ 실패:\\ (.+?)$",
   "zh": "转换 SQL 执行失败: {0}"
  },
  {
   "en": "Could not parse the transformation SQL: {0}",
   "es": "No se pudo analizar el SQL de transformación: {0}",
   "ja": "変換 SQL を解析できませんでした: {0}",
   "ko": "변환 SQL 을 해석하지 못했습니다: {0}",
   "re": "^변환\\ SQL\\ 을\\ 해석하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法解析转换 SQL: {0}"
  },
  {
   "en": "The transformation result has no join key: {0}",
   "es": "El resultado de la transformación no tiene clave de unión: {0}",
   "ja": "変換結果に結合キーがありません: {0}",
   "ko": "변환 결과에 조인 키가 없습니다: {0}",
   "re": "^변환\\ 결과에\\ 조인\\ 키가\\ 없습니다:\\ (.+?)$",
   "zh": "转换结果中没有关联键: {0}"
  },
  {
   "en": "The transformation result has no timestamp column '{0}'.",
   "es": "El resultado de la transformación no tiene la columna de marca de tiempo '{0}'.",
   "ja": "変換結果にタイムスタンプカラム '{0}' がありません。",
   "ko": "변환 결과에 타임스탬프 컬럼 '{0}' 이 없습니다.",
   "re": "^변환\\ 결과에\\ 타임스탬프\\ 컬럼\\ '(.+?)'\\ 이\\ 없습니다\\.$",
   "zh": "转换结果中没有时间戳列 '{0}'。"
  },
  {
   "en": "The transformation result has no column for feature '{0}'.",
   "es": "El resultado de la transformación no tiene la columna de la característica '{0}'.",
   "ja": "変換結果にフィーチャー '{0}' のカラムがありません。",
   "ko": "변환 결과에 피처 '{0}' 컬럼이 없습니다.",
   "re": "^변환\\ 결과에\\ 피처\\ '(.+?)'\\ 컬럼이\\ 없습니다\\.$",
   "zh": "转换结果中没有特征 '{0}' 的列。"
  },
  {
   "en": "Blocked by the security scan policy — {0}",
   "es": "Bloqueado por la política de análisis de seguridad — {0}",
   "ja": "セキュリティスキャンポリシーによりブロックされました — {0}",
   "ko": "보안 스캔 정책에 막혔습니다 — {0}",
   "re": "^보안\\ 스캔\\ 정책에\\ 막혔습니다\\ —\\ (.+?)$",
   "zh": "已被安全扫描策略拦截 — {0}"
  },
  {
   "en": "Security patch {0} failed: {1}",
   "es": "Error en el parche de seguridad {0}: {1}",
   "ja": "セキュリティパッチ {0} に失敗しました: {1}",
   "ko": "보안 패치 {0}에 실패했습니다: {1}",
   "re": "^보안\\ 패치\\ (.+?)에\\ 실패했습니다:\\ (.+?)$",
   "zh": "安全补丁 {0} 失败: {1}"
  },
  {
   "en": "Could not change the replica count: {0}",
   "es": "No se pudo cambiar el número de réplicas: {0}",
   "ja": "レプリカ数を変更できませんでした: {0}",
   "ko": "복제 수를 바꾸지 못했습니다: {0}",
   "re": "^복제\\ 수를\\ 바꾸지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法修改副本数: {0}"
  },
  {
   "en": "Volume '{0}' is in the {1} namespace, so it cannot be attached to the simulator ({2}). Only volumes created in the {3} namespace in volume management can be used.",
   "es": "El volumen '{0}' está en el espacio de nombres {1}, por lo que no se puede conectar al simulador ({2}). Solo se pueden usar volúmenes creados en el espacio de nombres {3} desde la gestión de volúmenes.",
   "ja": "ボリューム '{0}' は {1} ネームスペースにあるため、シミュレーター({2})に接続できません — ボリューム管理で {3} ネームスペースに作成したボリュームのみ使用できます。",
   "ko": "볼륨 '{0}' 은 {1} 네임스페이스에 있어 시뮬레이터({2})에 붙일 수 없습니다 — 볼륨 관리에서 {3} 네임스페이스로 만든 볼륨만 됩니다.",
   "re": "^볼륨\\ '(.+?)'\\ 은\\ (.+?)\\ 네임스페이스에\\ 있어\\ 시뮬레이터\\((.+?)\\)에\\ 붙일\\ 수\\ 없습니다\\ —\\ 볼륨\\ 관리에서\\ (.+?)\\ 네임스페이스로\\ 만든\\ 볼륨만\\ 됩니다\\.$",
   "zh": "卷 '{0}' 位于 {1} 命名空间,无法挂载到模拟器({2})— 仅可使用在卷管理中于 {3} 命名空间创建的卷。"
  },
  {
   "en": "Volume '{0}' is already attached.",
   "es": "El volumen '{0}' ya está conectado.",
   "ja": "ボリューム '{0}' は既に接続されています。",
   "ko": "볼륨 '{0}' 은(는) 이미 연결되어 있습니다.",
   "re": "^볼륨\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 연결되어\\ 있습니다\\.$",
   "zh": "卷 '{0}' 已挂载。"
  },
  {
   "en": "You do not have permission to use volume '{0}' (owner and shared users only).",
   "es": "No tiene permiso para usar el volumen '{0}' (solo el propietario y los usuarios con quienes se comparte).",
   "ja": "ボリューム '{0}' を使用する権限がありません(所有者・共有対象のみ)。",
   "ko": "볼륨 '{0}' 을 쓸 권한이 없습니다(주인·공유 대상만).",
   "re": "^볼륨\\ '(.+?)'\\ 을\\ 쓸\\ 권한이\\ 없습니다\\(주인·공유\\ 대상만\\)\\.$",
   "zh": "您没有使用卷 '{0}' 的权限(仅限所有者和共享对象)。"
  },
  {
   "en": "Cannot delete volume '{0}' because other resources reference it.",
   "es": "No se puede eliminar el volumen '{0}' porque hay recursos que lo referencian.",
   "ja": "ボリューム '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "볼륨 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^볼륨\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用卷 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Volume '{0}' was not found.",
   "es": "No se encontró el volumen '{0}'.",
   "ja": "ボリューム '{0}' が見つかりません。",
   "ko": "볼륨 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^볼륨\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到卷 '{0}'。"
  },
  {
   "en": "Volume '{0}' has not been created yet (use 'Create' in the volume details).",
   "es": "El volumen '{0}' aún no se ha creado (use 'Crear' en los detalles del volumen).",
   "ja": "ボリューム '{0}' はまだ作成されていません(ボリューム詳細で「作成」してください)。",
   "ko": "볼륨 '{0}' 이 아직 생성되지 않았습니다(볼륨 상세에서 '생성').",
   "re": "^볼륨\\ '(.+?)'\\ 이\\ 아직\\ 생성되지\\ 않았습니다\\(볼륨\\ 상세에서\\ '생성'\\)\\.$",
   "zh": "卷 '{0}' 尚未创建(请在卷详情中点击“创建”)。"
  },
  {
   "en": "The PVC of volume {0} is not in the workspace namespace ({1}) — it is a volume created in another namespace or one not yet 'created'. Only volumes in the same namespace as the workspace can be attached (check the namespace and status in the volume details)",
   "es": "El PVC del volumen {0} no está en el namespace del workspace ({1}): es un volumen creado en otro namespace o que aún no se ha 'creado'. Solo se pueden conectar volúmenes del mismo namespace que el workspace (compruebe el namespace y el estado en los detalles del volumen)",
   "ja": "ボリューム {0} の PVC がワークスペースの名前空間({1})にありません — 別の名前空間で作成したボリュームか、まだ「作成」していないボリュームです。ワークスペースと同じ名前空間のボリュームのみ接続できます(ボリューム詳細の名前空間・状態を確認)",
   "ko": "볼륨 {0} 의 PVC 가 작업공간 네임스페이스({1})에 없습니다 — 다른 네임스페이스에 만든 볼륨이거나 아직 '생성'하지 않은 볼륨입니다. 작업공간과 같은 네임스페이스의 볼륨만 붙일 수 있습니다(볼륨 상세의 네임스페이스·상태 확인)",
   "re": "^볼륨\\ (.+?)\\ 의\\ PVC\\ 가\\ 작업공간\\ 네임스페이스\\((.+?)\\)에\\ 없습니다\\ —\\ 다른\\ 네임스페이스에\\ 만든\\ 볼륨이거나\\ 아직\\ '생성'하지\\ 않은\\ 볼륨입니다\\.\\ 작업공간과\\ 같은\\ 네임스페이스의\\ 볼륨만\\ 붙일\\ 수\\ 있습니다\\(볼륨\\ 상세의\\ 네임스페이스·상태\\ 확인\\)$",
   "zh": "卷 {0} 的 PVC 不在工作区命名空间({1})中 — 这是在其他命名空间创建的卷，或尚未“创建”的卷。只能挂载与工作区位于同一命名空间的卷(请在卷详情中确认命名空间和状态)"
  },
  {
   "en": "Volume {0} has no mount path (specify a path starting with /)",
   "es": "El volumen {0} no tiene ruta de montaje (indique una ruta que empiece por /)",
   "ja": "ボリューム {0} のマウントパスがありません(/ で始まるパスを指定してください)",
   "ko": "볼륨 {0} 의 마운트 경로가 없습니다(/로 시작하는 경로를 지정하세요)",
   "re": "^볼륨\\ (.+?)\\ 의\\ 마운트\\ 경로가\\ 없습니다\\(/로\\ 시작하는\\ 경로를\\ 지정하세요\\)$",
   "zh": "卷 {0} 没有挂载路径(请指定以 / 开头的路径)"
  },
  {
   "en": "Cannot attach because the volume state is '{0}'.",
   "es": "No se puede conectar porque el estado del volumen es '{0}'.",
   "ja": "ボリュームの状態が '{0}' のため接続できません。",
   "ko": "볼륨 상태가 '{0}' 라 연결할 수 없습니다.",
   "re": "^볼륨\\ 상태가\\ '(.+?)'\\ 라\\ 연결할\\ 수\\ 없습니다\\.$",
   "zh": "卷状态为 '{0}',无法挂载。"
  },
  {
   "en": "Up to {0} volumes can be attached.",
   "es": "Se pueden conectar hasta {0} volúmenes.",
   "ja": "ボリュームは {0} 個まで接続できます。",
   "ko": "볼륨은 {0}개까지 붙일 수 있습니다.",
   "re": "^볼륨은\\ (.+?)개까지\\ 붙일\\ 수\\ 있습니다\\.$",
   "zh": "最多可挂载 {0} 个卷。"
  },
  {
   "en": "Volume not found: {0}",
   "es": "No se encontró el volumen: {0}",
   "ja": "ボリュームが見つかりません: {0}",
   "ko": "볼륨을 찾을 수 없습니다: {0}",
   "re": "^볼륨을\\ 찾을\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "未找到卷: {0}"
  },
  {
   "en": "Could not verify the volume's namespace: {0}",
   "es": "No se pudo verificar el espacio de nombres del volumen: {0}",
   "ja": "ボリュームのネームスペースを確認できませんでした: {0}",
   "ko": "볼륨의 네임스페이스를 확인하지 못했습니다: {0}",
   "re": "^볼륨의\\ 네임스페이스를\\ 확인하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法确认卷的命名空间: {0}"
  },
  {
   "en": "SFTP can only be enabled when the volume is in 'available' or 'inUse' state (currently '{0}').",
   "es": "SFTP solo se puede habilitar cuando el volumen está en estado 'available' o 'inUse' (actualmente '{0}').",
   "ja": "ボリュームが 'available' または 'inUse' 状態のときのみ SFTP を有効にできます(現在 '{0}')。",
   "ko": "볼륨이 'available' 또는 'inUse' 상태일 때만 SFTP 를 활성화할 수 있습니다(현재 '{0}').",
   "re": "^볼륨이\\ 'available'\\ 또는\\ 'inUse'\\ 상태일\\ 때만\\ SFTP\\ 를\\ 활성화할\\ 수\\ 있습니다\\(현재\\ '(.+?)'\\)\\.$",
   "zh": "仅当卷处于 'available' 或 'inUse' 状态时才能启用 SFTP(当前 '{0}')。"
  },
  {
   "en": "Cannot delete the volume because it is in '{0}' state.",
   "es": "No se puede eliminar el volumen porque está en estado '{0}'.",
   "ja": "ボリュームが '{0}' 状態のため削除できません。",
   "ko": "볼륨이 '{0}' 상태라 삭제할 수 없습니다.",
   "re": "^볼륨이\\ '(.+?)'\\ 상태라\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "卷处于 '{0}' 状态,无法删除。"
  },
  {
   "en": "Cannot modify the volume because it is in '{0}' state.",
   "es": "No se puede modificar el volumen porque está en estado '{0}'.",
   "ja": "ボリュームが '{0}' 状態のため変更できません。",
   "ko": "볼륨이 '{0}' 상태라 수정할 수 없습니다.",
   "re": "^볼륨이\\ '(.+?)'\\ 상태라\\ 수정할\\ 수\\ 없습니다\\.$",
   "zh": "卷处于 '{0}' 状态,无法修改。"
  },
  {
   "en": "Parent menu item '{0}' was not found.",
   "es": "No se encontró el elemento de menú padre '{0}'.",
   "ja": "親メニュー項目 '{0}' が見つかりません。",
   "ko": "부모 메뉴 항목 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^부모\\ 메뉴\\ 항목\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到父菜单项 '{0}'。"
  },
  {
   "en": "Parent chunk '{0}' was not found.",
   "es": "No se encontró el fragmento padre '{0}'.",
   "ja": "親チャンク '{0}' が見つかりません。",
   "ko": "부모 청크 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^부모\\ 청크\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到父分块 '{0}'。"
  },
  {
   "en": "The attached volume was not found ({0}). The volume was deleted or is not in the {1} namespace. Fix the volume list while stopped, then start.",
   "es": "No se encontró el volumen conectado ({0}). El volumen se eliminó o no está en el espacio de nombres {1}. Corrija la lista de volúmenes con el entorno detenido y luego inícielo.",
   "ja": "接続したボリュームが見つかりません({0})— ボリュームが削除されたか、{1} ネームスペースにありません。停止した状態でボリューム一覧を修正してから開始してください。",
   "ko": "붙인 볼륨을 찾을 수 없습니다({0}) — 볼륨이 지워졌거나 {1} 네임스페이스에 없습니다. 멈춘 상태에서 볼륨 목록을 고친 뒤 시작하세요.",
   "re": "^붙인\\ 볼륨을\\ 찾을\\ 수\\ 없습니다\\((.+?)\\)\\ —\\ 볼륨이\\ 지워졌거나\\ (.+?)\\ 네임스페이스에\\ 없습니다\\.\\ 멈춘\\ 상태에서\\ 볼륨\\ 목록을\\ 고친\\ 뒤\\ 시작하세요\\.$",
   "zh": "未找到已挂载的卷({0})— 该卷已被删除或不在 {1} 命名空间中。请在停止状态下修改卷列表后再启动。"
  },
  {
   "en": "Branch '{0}' does not exist.",
   "es": "La rama '{0}' no existe.",
   "ja": "ブランチ '{0}' がありません。",
   "ko": "브랜치 '{0}' 가 없습니다.",
   "re": "^브랜치\\ '(.+?)'\\ 가\\ 없습니다\\.$",
   "zh": "分支 '{0}' 不存在。"
  },
  {
   "en": "Multiple branches '{0}' already exist. Please try again shortly.",
   "es": "Ya existen varias ramas '{0}'. Inténtelo de nuevo en unos momentos.",
   "ja": "ブランチ '{0}' が既に複数あります — しばらくしてからもう一度お試しください。",
   "ko": "브랜치 '{0}' 가 이미 여러 개 있습니다 — 잠시 뒤 다시 시도하세요.",
   "re": "^브랜치\\ '(.+?)'\\ 가\\ 이미\\ 여러\\ 개\\ 있습니다\\ —\\ 잠시\\ 뒤\\ 다시\\ 시도하세요\\.$",
   "zh": "分支 '{0}' 已存在多个 — 请稍后重试。"
  },
  {
   "en": "Could not read branches: {0}",
   "es": "No se pudieron leer las ramas: {0}",
   "ja": "ブランチを読み取れませんでした: {0}",
   "ko": "브랜치를 읽지 못했습니다: {0}",
   "re": "^브랜치를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取分支: {0}"
  },
  {
   "en": "Could not verify branches: {0}",
   "es": "No se pudieron verificar las ramas: {0}",
   "ja": "ブランチを確認できませんでした: {0}",
   "ko": "브랜치를 확인하지 못했습니다: {0}",
   "re": "^브랜치를\\ 확인하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法确认分支: {0}"
  },
  {
   "en": "Failed to set password ({0}): {1}",
   "es": "Error al establecer la contraseña ({0}): {1}",
   "ja": "パスワードの設定に失敗しました({0}): {1}",
   "ko": "비밀번호 설정 실패({0}): {1}",
   "re": "^비밀번호\\ 설정\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "设置密码失败({0}): {1}"
  },
  {
   "en": "The password was not accepted: {0}",
   "es": "No se aceptó la contraseña: {0}",
   "ja": "パスワードが受け付けられませんでした: {0}",
   "ko": "비밀번호를 받아들이지 않았습니다: {0}",
   "re": "^비밀번호를\\ 받아들이지\\ 않았습니다:\\ (.+?)$",
   "zh": "密码未被接受: {0}"
  },
  {
   "en": "Build '{0}' was not found.",
   "es": "No se encontró la compilación '{0}'.",
   "ja": "ビルド '{0}' が見つかりません。",
   "ko": "빌드 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^빌드\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到构建 '{0}'。"
  },
  {
   "en": "Build {0} ({1}) default instructions",
   "es": "Instrucciones predeterminadas de la compilación {0} ({1})",
   "ja": "ビルド {0} ({1}) の既定指示",
   "ko": "빌드 {0} ({1}) 기본 지침",
   "re": "^빌드\\ (.+?)\\ \\((.+?)\\)\\ 기본\\ 지침$",
   "zh": "构建 {0} ({1}) 默认指令"
  },
  {
   "en": "Could not retrieve the build log: {0}",
   "es": "No se pudo obtener el registro de compilación: {0}",
   "ja": "ビルドログを取得できませんでした: {0}",
   "ko": "빌드 로그를 가져오지 못했습니다: {0}",
   "re": "^빌드\\ 로그를\\ 가져오지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取构建日志: {0}"
  },
  {
   "en": "Build execution failed: {0}",
   "es": "Error al ejecutar la compilación: {0}",
   "ja": "ビルドの実行に失敗しました: {0}",
   "ko": "빌드 실행에 실패했습니다: {0}",
   "re": "^빌드\\ 실행에\\ 실패했습니다:\\ (.+?)$",
   "zh": "构建执行失败: {0}"
  },
  {
   "en": "Could not run the build workflow: {0}",
   "es": "No se pudo ejecutar el flujo de trabajo de compilación: {0}",
   "ja": "ビルドワークフローを実行できませんでした: {0}",
   "ko": "빌드 워크플로를 돌리지 못했습니다: {0}",
   "re": "^빌드\\ 워크플로를\\ 돌리지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法运行构建工作流: {0}"
  },
  {
   "en": "Build image {0} differs from this build's commit image {1}.",
   "es": "La imagen de compilación {0} difiere de la imagen del commit de esta compilación {1}.",
   "ja": "ビルドイメージ {0} がこのビルドのコミットイメージ {1} と異なります。",
   "ko": "빌드 이미지 {0} 가 이 빌드의 커밋 이미지 {1} 와 다릅니다.",
   "re": "^빌드\\ 이미지\\ (.+?)\\ 가\\ 이\\ 빌드의\\ 커밋\\ 이미지\\ (.+?)\\ 와\\ 다릅니다\\.$",
   "zh": "构建镜像 {0} 与本次构建的提交镜像 {1} 不一致。"
  },
  {
   "en": "Could not create the build job: {0}",
   "es": "No se pudo crear el trabajo de compilación: {0}",
   "ja": "ビルドジョブを作成できませんでした: {0}",
   "ko": "빌드 작업을 만들지 못했습니다: {0}",
   "re": "^빌드\\ 작업을\\ 만들지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法创建构建作业: {0}"
  },
  {
   "en": "Build removed, back to pack {0} default instructions",
   "es": "Compilación retirada; se vuelve a las instrucciones predeterminadas del paquete {0}",
   "ja": "ビルドを外してパック {0} の既定指示へ",
   "ko": "빌드를 내려 팩 {0} 기본 지침으로",
   "re": "^빌드를\\ 내려\\ 팩\\ (.+?)\\ 기본\\ 지침으로$",
   "zh": "撤下构建，恢复为包 {0} 默认指令"
  },
  {
   "en": "User '{0}' has no linked Gitea account.",
   "es": "El usuario '{0}' no tiene ninguna cuenta de Gitea vinculada.",
   "ja": "ユーザー '{0}' に連携された Gitea アカウントがありません。",
   "ko": "사용자 '{0}' 에 연결된 Gitea 계정이 없습니다.",
   "re": "^사용자\\ '(.+?)'\\ 에\\ 연결된\\ Gitea\\ 계정이\\ 없습니다\\.$",
   "zh": "用户 '{0}' 没有关联的 Gitea 账户。"
  },
  {
   "en": "User '{0}' was not found.",
   "es": "No se encontró el usuario '{0}'.",
   "ja": "ユーザー '{0}' が見つかりません。",
   "ko": "사용자 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^사용자\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到用户 '{0}'。"
  },
  {
   "en": "Absence settings for user '{0}' were not found.",
   "es": "No se encontró la configuración de ausencia del usuario '{0}'.",
   "ja": "ユーザー '{0}' の不在設定が見つかりません。",
   "ko": "사용자 '{0}' 의 부재 설정을 찾을 수 없습니다.",
   "re": "^사용자\\ '(.+?)'\\ 의\\ 부재\\ 설정을\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到用户 '{0}' 的离岗设置。"
  },
  {
   "en": "User update failed ({0}): {1}",
   "es": "Error al actualizar el usuario ({0}): {1}",
   "ja": "ユーザーの更新に失敗しました({0}): {1}",
   "ko": "사용자 갱신 실패({0}): {1}",
   "re": "^사용자\\ 갱신\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "用户更新失败({0}): {1}"
  },
  {
   "en": "User list lookup failed ({0})",
   "es": "Error al consultar la lista de usuarios ({0})",
   "ja": "ユーザー一覧の取得に失敗しました({0})",
   "ko": "사용자 목록 조회 실패({0})",
   "re": "^사용자\\ 목록\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "用户列表查询失败({0})"
  },
  {
   "en": "User deletion failed ({0}): {1}",
   "es": "Error al eliminar el usuario ({0}): {1}",
   "ja": "ユーザーの削除に失敗しました({0}): {1}",
   "ko": "사용자 삭제 실패({0}): {1}",
   "re": "^사용자\\ 삭제\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "用户删除失败({0}): {1}"
  },
  {
   "en": "User creation failed ({0}): {1}",
   "es": "Error al crear el usuario ({0}): {1}",
   "ja": "ユーザーの作成に失敗しました({0}): {1}",
   "ko": "사용자 생성 실패({0}): {1}",
   "re": "^사용자\\ 생성\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "用户创建失败({0}): {1}"
  },
  {
   "en": "User creation failed. (status={0})",
   "es": "Error al crear el usuario. (status={0})",
   "ja": "ユーザーの作成に失敗しました。(status={0})",
   "ko": "사용자 생성에 실패했습니다. (status={0})",
   "re": "^사용자\\ 생성에\\ 실패했습니다\\.\\ \\(status=(.+?)\\)$",
   "zh": "用户创建失败。(status={0})"
  },
  {
   "en": "Cannot connect to the user service: {0}",
   "es": "No se puede conectar con el servicio de usuarios: {0}",
   "ja": "ユーザーサービスに接続できません: {0}",
   "ko": "사용자 서비스에 연결할 수 없습니다: {0}",
   "re": "^사용자\\ 서비스에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到用户服务: {0}"
  },
  {
   "en": "User widget '{0}' was not found.",
   "es": "No se encontró el widget de usuario '{0}'.",
   "ja": "ユーザーウィジェット '{0}' が見つかりません。",
   "ko": "사용자 위젯 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^사용자\\ 위젯\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到用户小部件 '{0}'。"
  },
  {
   "en": "User lookup failed ({0})",
   "es": "Error al consultar el usuario ({0})",
   "ja": "ユーザーの取得に失敗しました({0})",
   "ko": "사용자 조회 실패({0})",
   "re": "^사용자\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "用户查询失败({0})"
  },
  {
   "en": "User template '{0}' was not found.",
   "es": "No se encontró la plantilla de usuario '{0}'.",
   "ja": "ユーザーテンプレート '{0}' が見つかりません。",
   "ko": "사용자 템플릿 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^사용자\\ 템플릿\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到用户模板 '{0}'。"
  },
  {
   "en": "Deletion failed: {0}",
   "es": "Error al eliminar: {0}",
   "ja": "削除に失敗しました: {0}",
   "ko": "삭제 실패: {0}",
   "re": "^삭제\\ 실패:\\ (.+?)$",
   "zh": "删除失败: {0}"
  },
  {
   "en": "Parent comment '{0}' was not found.",
   "es": "No se encontró el comentario padre '{0}'.",
   "ja": "親コメント '{0}' が見つかりません。",
   "ko": "상위 댓글 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^상위\\ 댓글\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到父评论 '{0}'。"
  },
  {
   "en": "Exceeds the {0}MB limit",
   "es": "Supera el límite de {0} MB",
   "ja": "上限 {0}MB を超えています",
   "ko": "상한 {0}MB 초과",
   "re": "^상한\\ (.+?)MB\\ 초과$",
   "zh": "超过 {0}MB 上限"
  },
  {
   "en": "Could not refresh: {0}",
   "es": "No se pudo actualizar: {0}",
   "ja": "更新できませんでした: {0}",
   "ko": "새로 고치지 못했습니다: {0}",
   "re": "^새로\\ 고치지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法刷新: {0}"
  },
  {
   "en": "Sandbox '{0}' was not found.",
   "es": "No se encontró el sandbox '{0}'.",
   "ja": "サンドボックス '{0}' が見つかりません。",
   "ko": "샌드박스 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^샌드박스\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到沙箱 '{0}'。"
  },
  {
   "en": "The sandbox has no attached volume '{0}'.",
   "es": "El sandbox no tiene el volumen '{0}' conectado.",
   "ja": "サンドボックスに接続されたボリューム '{0}' がありません。",
   "ko": "샌드박스에 연결된 볼륨 '{0}' 이(가) 없습니다.",
   "re": "^샌드박스에\\ 연결된\\ 볼륨\\ '(.+?)'\\ 이\\(가\\)\\ 없습니다\\.$",
   "zh": "沙箱没有已挂载的卷 '{0}'。"
  },
  {
   "en": "Service '{0}' was not found.",
   "es": "No se encontró el servicio '{0}'.",
   "ja": "サービス '{0}' が見つかりません。",
   "ko": "서비스 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^서비스\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到服务 '{0}'。"
  },
  {
   "en": "Service account lookup failed ({0})",
   "es": "Error al consultar la cuenta de servicio ({0})",
   "ja": "サービスアカウントの取得に失敗しました({0})",
   "ko": "서비스 계정 조회 실패({0})",
   "re": "^서비스\\ 계정\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "服务账户查询失败({0})"
  },
  {
   "en": "Failed to enable the service account ({0}): {1}",
   "es": "Error al habilitar la cuenta de servicio ({0}): {1}",
   "ja": "サービスアカウントの有効化に失敗しました({0}): {1}",
   "ko": "서비스 계정 켜기 실패({0}): {1}",
   "re": "^서비스\\ 계정\\ 켜기\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "启用服务账户失败({0}): {1}"
  },
  {
   "en": "Could not change the service status: {0}",
   "es": "No se pudo cambiar el estado del servicio: {0}",
   "ja": "サービスの状態を変更できませんでした: {0}",
   "ko": "서비스 상태를 바꾸지 못했습니다: {0}",
   "re": "^서비스\\ 상태를\\ 바꾸지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法更改服务状态: {0}"
  },
  {
   "en": "Cannot create the service instance: {0}",
   "es": "No se puede crear la instancia del servicio: {0}",
   "ja": "サービスインスタンスを作成できません: {0}",
   "ko": "서비스 인스턴스를 만들 수 없습니다: {0}",
   "re": "^서비스\\ 인스턴스를\\ 만들\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法创建服务实例: {0}"
  },
  {
   "en": "Service client '{0}' is not defined.",
   "es": "El cliente de servicio '{0}' no está definido.",
   "ja": "サービスクライアント '{0}' は定義されていません。",
   "ko": "서비스 클라이언트 '{0}' 는 정의되어 있지 않습니다.",
   "re": "^서비스\\ 클라이언트\\ '(.+?)'\\ 는\\ 정의되어\\ 있지\\ 않습니다\\.$",
   "zh": "服务客户端 '{0}' 未定义。"
  },
  {
   "en": "Cannot delete serving '{0}' because other resources reference it.",
   "es": "No se puede eliminar el servicio '{0}' porque hay recursos que lo referencian.",
   "ja": "サービング '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "서빙 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^서빙\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用服务 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Serving '{0}' was not found.",
   "es": "No se encontró el servicio '{0}'.",
   "ja": "サービング '{0}' が見つかりません。",
   "ko": "서빙 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^서빙\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到服务 '{0}'。"
  },
  {
   "en": "Cannot create the serving resource: {0}",
   "es": "No se puede crear el recurso de serving: {0}",
   "ja": "サービングリソースを作成できません: {0}",
   "ko": "서빙 리소스를 만들 수 없습니다: {0}",
   "re": "^서빙\\ 리소스를\\ 만들\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法创建服务资源: {0}"
  },
  {
   "en": "Serving response error ({0}): {1}",
   "es": "Error de respuesta del serving ({0}): {1}",
   "ja": "サービングの応答エラー({0}): {1}",
   "ko": "서빙 응답 오류({0}): {1}",
   "re": "^서빙\\ 응답\\ 오류\\((.+?)\\):\\ (.+?)$",
   "zh": "服务响应错误({0}): {1}"
  },
  {
   "en": "Serving call failed: {0}",
   "es": "Error al llamar al serving: {0}",
   "ja": "サービングの呼び出しに失敗しました: {0}",
   "ko": "서빙 호출 실패: {0}",
   "re": "^서빙\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "服务调用失败: {0}"
  },
  {
   "en": "Cannot {1} because the serving is in '{0}' state.",
   "es": "No se puede {1} porque el serving está en estado '{0}'.",
   "ja": "サービングが '{0}' 状態のため {1} できません。",
   "ko": "서빙이 '{0}' 상태라 {1}할 수 없습니다.",
   "re": "^서빙이\\ '(.+?)'\\ 상태라\\ (.+?)할\\ 수\\ 없습니다\\.$",
   "zh": "服务处于 '{0}' 状态,无法{1}。"
  },
  {
   "en": "Cannot delete the serving because it is in '{0}' state.",
   "es": "No se puede eliminar el serving porque está en estado '{0}'.",
   "ja": "サービングが '{0}' 状態のため削除できません。",
   "ko": "서빙이 '{0}' 상태라 삭제할 수 없습니다.",
   "re": "^서빙이\\ '(.+?)'\\ 상태라\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "服务处于 '{0}' 状态,无法删除。"
  },
  {
   "en": "Setting '{0}' was not found.",
   "es": "No se encontró la configuración '{0}'.",
   "ja": "設定 '{0}' が見つかりません。",
   "ko": "설정 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^설정\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到设置 '{0}'。"
  },
  {
   "en": "Settings management (ExternalAiServices) cannot be queried, so cannot {0}.",
   "es": "No se puede consultar la gestión de configuración (ExternalAiServices), por lo que no se puede {0}.",
   "ja": "設定管理(ExternalAiServices)を照会できないため {0} できません。",
   "ko": "설정 관리(ExternalAiServices)를 조회할 수 없어 {0}할 수 없습니다.",
   "re": "^설정\\ 관리\\(ExternalAiServices\\)를\\ 조회할\\ 수\\ 없어\\ (.+?)할\\ 수\\ 없습니다\\.$",
   "zh": "无法查询设置管理(ExternalAiServices),因此无法{0}。"
  },
  {
   "en": "This external AI service is not registered in settings management: {0}",
   "es": "Este servicio de IA externo no está registrado en la gestión de configuración: {0}",
   "ja": "設定管理に登録されていない外部 AI サービスです: {0}",
   "ko": "설정 관리에 등록되지 않은 외부 AI 서비스입니다: {0}",
   "re": "^설정\\ 관리에\\ 등록되지\\ 않은\\ 외부\\ AI\\ 서비스입니다:\\ (.+?)$",
   "zh": "该外部 AI 服务未在设置管理中注册: {0}"
  },
  {
   "en": "External AI service '{0}' was deleted from settings management, so cannot {1}.",
   "es": "El servicio de IA externo '{0}' se eliminó de la gestión de configuración, por lo que no se puede {1}.",
   "ja": "設定管理から外部 AI サービス '{0}' が削除されたため {1} できません。",
   "ko": "설정 관리에서 외부 AI 서비스 '{0}' 가 삭제되어 {1}할 수 없습니다.",
   "re": "^설정\\ 관리에서\\ 외부\\ AI\\ 서비스\\ '(.+?)'\\ 가\\ 삭제되어\\ (.+?)할\\ 수\\ 없습니다\\.$",
   "zh": "外部 AI 服务 '{0}' 已从设置管理中删除,因此无法{1}。"
  },
  {
   "en": "Setting key '{0}' already exists.",
   "es": "La clave de configuración '{0}' ya existe.",
   "ja": "設定キー '{0}' は既に存在します。",
   "ko": "설정 키 '{0}' 은(는) 이미 존재합니다.",
   "re": "^설정\\ 키\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "设置键 '{0}' 已存在。"
  },
  {
   "en": "Cannot build because the source repository could not be synchronized: {0}",
   "es": "No se puede compilar porque no se pudo sincronizar el repositorio de origen: {0}",
   "ja": "ソースリポジトリを合わせられなかったためビルドできません: {0}",
   "ko": "소스 저장소를 맞추지 못해 빌드할 수 없습니다: {0}",
   "re": "^소스\\ 저장소를\\ 맞추지\\ 못해\\ 빌드할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法同步源仓库,因此无法构建: {0}"
  },
  {
   "en": "Could not change the automatic build setting of the source repository: {0}",
   "es": "No se pudo cambiar la configuración de compilación automática del repositorio de origen: {0}",
   "ja": "ソースリポジトリの自動ビルド設定を変更できませんでした: {0}",
   "ko": "소스 저장소의 자동 빌드 설정을 바꾸지 못했습니다: {0}",
   "re": "^소스\\ 저장소의\\ 자동\\ 빌드\\ 설정을\\ 바꾸지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法修改源仓库的自动构建设置: {0}"
  },
  {
   "en": "This field cannot be modified: {0}",
   "es": "Este campo no se puede modificar: {0}",
   "ja": "変更できないフィールドです: {0}",
   "ko": "수정할 수 없는 필드입니다: {0}",
   "re": "^수정할\\ 수\\ 없는\\ 필드입니다:\\ (.+?)$",
   "zh": "该字段无法修改: {0}"
  },
  {
   "en": "Collection failed: {0}",
   "es": "Error en la recopilación: {0}",
   "ja": "収集に失敗しました: {0}",
   "ko": "수집 실패: {0}",
   "re": "^수집\\ 실패:\\ (.+?)$",
   "zh": "采集失败: {0}"
  },
  {
   "en": "Collection run {0} ({1})",
   "es": "Ejecución de recopilación {0} ({1})",
   "ja": "収集の実行 {0} ({1})",
   "ko": "수집 실행 {0} ({1})",
   "re": "^수집\\ 실행\\ (.+?)\\ \\((.+?)\\)$",
   "zh": "采集运行 {0} ({1})"
  },
  {
   "en": "Sweep '{0}' is not running.",
   "es": "El barrido '{0}' no está en ejecución.",
   "ja": "スイープ '{0}' は実行中ではありません。",
   "ko": "스윕 '{0}' 은(는) 실행 중이 아닙니다.",
   "re": "^스윕\\ '(.+?)'\\ 은\\(는\\)\\ 실행\\ 중이\\ 아닙니다\\.$",
   "zh": "扫描 '{0}' 未在运行。"
  },
  {
   "en": "Sweep '{0}' is running, so it cannot be deleted. Stop it first.",
   "es": "El barrido '{0}' está en ejecución, por lo que no se puede eliminar. Deténgalo primero.",
   "ja": "スイープ '{0}' は実行中のため削除できません。先に停止してください。",
   "ko": "스윕 '{0}' 은(는) 실행 중이라 삭제할 수 없습니다. 먼저 중지하세요.",
   "re": "^스윕\\ '(.+?)'\\ 은\\(는\\)\\ 실행\\ 중이라\\ 삭제할\\ 수\\ 없습니다\\.\\ 먼저\\ 중지하세요\\.$",
   "zh": "扫描 '{0}' 正在运行,无法删除,请先停止。"
  },
  {
   "en": "Sweep '{0}' was not found.",
   "es": "No se encontró el barrido '{0}'.",
   "ja": "スイープ '{0}' が見つかりません。",
   "ko": "스윕 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^스윕\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到扫描 '{0}'。"
  },
  {
   "en": "Cannot delete script '{0}' because other resources reference it.",
   "es": "No se puede eliminar el script '{0}' porque hay recursos que lo referencian.",
   "ja": "スクリプト '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "스크립트 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^스크립트\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用脚本 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Script '{0}' was not found.",
   "es": "No se encontró el script '{0}'.",
   "ja": "スクリプト '{0}' が見つかりません。",
   "ko": "스크립트 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^스크립트\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到脚本 '{0}'。"
  },
  {
   "en": "The content of script {0} is empty.",
   "es": "El contenido del script {0} está vacío.",
   "ja": "スクリプト {0} の内容が空です。",
   "ko": "스크립트 {0} 의 내용이 비어 있습니다.",
   "re": "^스크립트\\ (.+?)\\ 의\\ 내용이\\ 비어\\ 있습니다\\.$",
   "zh": "脚本 {0} 的内容为空。"
  },
  {
   "en": "The script body exceeds the execution limit ({0} bytes).",
   "es": "El cuerpo del script supera el límite de ejecución ({0} bytes).",
   "ja": "スクリプト本文が実行上限({0} バイト)を超えています。",
   "ko": "스크립트 본문이 실행 상한({0} 바이트)을 넘습니다.",
   "re": "^스크립트\\ 본문이\\ 실행\\ 상한\\((.+?)\\ 바이트\\)을\\ 넘습니다\\.$",
   "zh": "脚本正文超过执行上限({0} 字节)。"
  },
  {
   "en": "Cannot parse the schema document as JSON: {0}",
   "es": "No se puede interpretar el documento de esquema como JSON: {0}",
   "ja": "スキーマドキュメントを JSON として解析できません: {0}",
   "ko": "스키마 문서를 JSON 으로 해석할 수 없습니다: {0}",
   "re": "^스키마\\ 문서를\\ JSON\\ 으로\\ 해석할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法将架构文档解析为 JSON: {0}"
  },
  {
   "en": "The nesting depth of the schema document exceeds the limit ({0}).",
   "es": "La profundidad de anidamiento del documento de esquema supera el límite ({0}).",
   "ja": "スキーマドキュメントのネストの深さが上限({0})を超えました。",
   "ko": "스키마 문서의 중첩 깊이가 상한({0})을 넘었습니다.",
   "re": "^스키마\\ 문서의\\ 중첩\\ 깊이가\\ 상한\\((.+?)\\)을\\ 넘었습니다\\.$",
   "zh": "架构文档的嵌套深度超过上限({0})。"
  },
  {
   "en": "Operation not in the schema: {0} {1}",
   "es": "Operación que no está en el esquema: {0} {1}",
   "ja": "スキーマにない操作です: {0} {1}",
   "ko": "스키마에 없는 작업입니다: {0} {1}",
   "re": "^스키마에\\ 없는\\ 작업입니다:\\ (.+?)\\ (.+?)$",
   "zh": "架构中不存在的操作: {0} {1}"
  },
  {
   "en": "The number of tools extracted from the schema exceeds the limit ({0}).",
   "es": "Las herramientas extraídas del esquema superan el límite ({0}).",
   "ja": "スキーマから抽出されたツールが上限({0} 個)を超えました。",
   "ko": "스키마에서 추출된 도구가 상한({0}개)을 넘었습니다.",
   "re": "^스키마에서\\ 추출된\\ 도구가\\ 상한\\((.+?)개\\)을\\ 넘었습니다\\.$",
   "zh": "从架构中提取的工具超过上限({0} 个)。"
  },
  {
   "en": "Promotion request '{0}' was not found.",
   "es": "No se encontró la solicitud de promoción '{0}'.",
   "ja": "昇格リクエスト '{0}' が見つかりません。",
   "ko": "승격 요청 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^승격\\ 요청\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到晋升请求 '{0}'。"
  },
  {
   "en": "Promotion is only allowed in the order dev → stage → prod ({0} → {1} is not allowed).",
   "es": "La promoción solo se permite en el orden dev → stage → prod ({0} → {1} no está permitido).",
   "ja": "昇格は dev → stage → prod の順序でのみ可能です({0} → {1} は不可)。",
   "ko": "승격은 dev → stage → prod 순서로만 할 수 있습니다({0} → {1} 불가).",
   "re": "^승격은\\ dev\\ →\\ stage\\ →\\ prod\\ 순서로만\\ 할\\ 수\\ 있습니다\\((.+?)\\ →\\ (.+?)\\ 불가\\)\\.$",
   "zh": "晋升只能按 dev → stage → prod 的顺序进行(不允许 {0} → {1})。"
  },
  {
   "en": "Approval request '{0}' was not found.",
   "es": "No se encontró la solicitud de aprobación '{0}'.",
   "ja": "承認リクエスト '{0}' が見つかりません。",
   "ko": "승인 요청 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^승인\\ 요청\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到审批请求 '{0}'。"
  },
  {
   "en": "The simulator approval line ({0}) has no approval steps. Add steps in approval line management.",
   "es": "La línea de aprobación del simulador ({0}) no tiene pasos de aprobación. Añada pasos en la gestión de líneas de aprobación.",
   "ja": "シミュレーター承認ライン({0})に承認ステップがありません — 承認ライン管理でステップを追加してください。",
   "ko": "시뮬레이터 결재선({0})에 결재 단계가 없습니다 — 결재선 관리에서 단계를 추가하세요.",
   "re": "^시뮬레이터\\ 결재선\\((.+?)\\)에\\ 결재\\ 단계가\\ 없습니다\\ —\\ 결재선\\ 관리에서\\ 단계를\\ 추가하세요\\.$",
   "zh": "模拟器审批流程({0})没有审批步骤 — 请在审批流程管理中添加步骤。"
  },
  {
   "en": "The simulator approval line ({0}) has no approval steps.",
   "es": "La línea de aprobación del simulador ({0}) no tiene pasos de aprobación.",
   "ja": "シミュレーター承認ライン({0})に承認ステップがありません。",
   "ko": "시뮬레이터 결재선({0})에 결재 단계가 없습니다.",
   "re": "^시뮬레이터\\ 결재선\\((.+?)\\)에\\ 결재\\ 단계가\\ 없습니다\\.$",
   "zh": "模拟器审批流程({0})没有审批步骤。"
  },
  {
   "en": "Cannot connect to the simulator runtime: {0}",
   "es": "No se puede conectar con el runtime del simulador: {0}",
   "ja": "シミュレーターランタイムに接続できません: {0}",
   "ko": "시뮬레이터 런타임에 연결할 수 없습니다: {0}",
   "re": "^시뮬레이터\\ 런타임에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到模拟器运行时: {0}"
  },
  {
   "en": "Synthetic user index (v{1}) of simulator synthetic batch '{0}'",
   "es": "Índice de usuarios sintéticos (v{1}) del lote sintético del simulador '{0}'",
   "ja": "シミュレーター合成バッチ '{0}' の合成ユーザーインデックス(v{1})",
   "ko": "시뮬레이터 합성 배치 '{0}' 의 합성사용자 색인(v{1})",
   "re": "^시뮬레이터\\ 합성\\ 배치\\ '(.+?)'\\ 의\\ 합성사용자\\ 색인\\(v(.+?)\\)$",
   "zh": "模拟器合成批次 '{0}' 的合成用户索引(v{1})"
  },
  {
   "en": "Each person can have up to {0} simulator environments. Delete unused environments before requesting a new one.",
   "es": "Cada persona puede tener hasta {0} entornos de simulador. Elimine los entornos que no use antes de solicitar uno nuevo.",
   "ja": "シミュレーター環境は 1 人あたり {0} 個までです — 使っていない環境を削除してから申請してください。",
   "ko": "시뮬레이터 환경은 한 사람당 {0}개까지입니다 — 쓰지 않는 환경을 지운 뒤 신청하세요.",
   "re": "^시뮬레이터\\ 환경은\\ 한\\ 사람당\\ (.+?)개까지입니다\\ —\\ 쓰지\\ 않는\\ 환경을\\ 지운\\ 뒤\\ 신청하세요\\.$",
   "zh": "每人最多可拥有 {0} 个模拟器环境 — 请先删除不用的环境后再申请。"
  },
  {
   "en": "System permission '{0}' cannot be deleted because the service uses it for checks.",
   "es": "El permiso de sistema '{0}' no se puede eliminar porque el servicio lo usa en las comprobaciones.",
   "ja": "システム権限 '{0}' はサービスが検査に使用しているため削除できません。",
   "ko": "시스템 권한 '{0}' 은(는) 서비스가 검사에 쓰고 있어 삭제할 수 없습니다.",
   "re": "^시스템\\ 권한\\ '(.+?)'\\ 은\\(는\\)\\ 서비스가\\ 검사에\\ 쓰고\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "系统权限 '{0}' 正被服务用于检查,无法删除。"
  },
  {
   "en": "System widget '{0}' has no override.",
   "es": "El widget del sistema '{0}' no tiene anulación.",
   "ja": "システムウィジェット '{0}' のオーバーライドがありません。",
   "ko": "시스템 위젯 '{0}' 의 오버라이드가 없습니다.",
   "re": "^시스템\\ 위젯\\ '(.+?)'\\ 의\\ 오버라이드가\\ 없습니다\\.$",
   "zh": "系统小部件 '{0}' 没有覆盖设置。"
  },
  {
   "en": "Point-in-time join failed ({0}): {1}",
   "es": "Error en la unión por punto en el tiempo ({0}): {1}",
   "ja": "時点結合に失敗しました({0}): {1}",
   "ko": "시점 조인 실패({0}): {1}",
   "re": "^시점\\ 조인\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "时间点关联失败({0}): {1}"
  },
  {
   "en": "Failed to update the secret key ({0})",
   "es": "Error al actualizar la clave secreta ({0})",
   "ja": "シークレットキーの更新に失敗しました({0})",
   "ko": "시크릿 키 갱신 실패({0})",
   "re": "^시크릿\\ 키\\ 갱신\\ 실패\\((.+?)\\)$",
   "zh": "更新密钥失败({0})"
  },
  {
   "en": "Failed to save the secret key ({0})",
   "es": "Error al guardar la clave secreta ({0})",
   "ja": "シークレットキーの保存に失敗しました({0})",
   "ko": "시크릿 키 저장 실패({0})",
   "re": "^시크릿\\ 키\\ 저장\\ 실패\\((.+?)\\)$",
   "zh": "保存密钥失败({0})"
  },
  {
   "en": "Could not read the secret key ({0})",
   "es": "No se pudo leer la clave secreta ({0})",
   "ja": "シークレットキーを読み取れませんでした({0})",
   "ko": "시크릿 키를 읽지 못했습니다({0})",
   "re": "^시크릿\\ 키를\\ 읽지\\ 못했습니다\\((.+?)\\)$",
   "zh": "无法读取密钥({0})"
  },
  {
   "en": "Could not prepare the real deployment: {0}",
   "es": "No se pudo preparar el despliegue real: {0}",
   "ja": "実デプロイを準備できませんでした: {0}",
   "ko": "실제 배포를 준비하지 못했습니다: {0}",
   "re": "^실제\\ 배포를\\ 준비하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法准备实际部署: {0}"
  },
  {
   "en": "To run as a real training job, the experiment needs a project, training image, and resource catalog (missing: {0}). Specify them in the experiment settings tab.",
   "es": "Para ejecutarlo como un trabajo de entrenamiento real, el experimento necesita un proyecto, una imagen de entrenamiento y un catálogo de recursos (falta: {0}). Especifíquelos en la pestaña de configuración del experimento.",
   "ja": "実際の学習ジョブとして実行するには、実験にプロジェクト・学習イメージ・リソースカタログが必要です(不足: {0})。実験の設定タブで指定してください。",
   "ko": "실제 학습 잡으로 실행하려면 실험에 프로젝트·학습 이미지·리소스 카탈로그가 있어야 합니다(빠짐: {0}). 실험 설정 탭에서 지정하세요.",
   "re": "^실제\\ 학습\\ 잡으로\\ 실행하려면\\ 실험에\\ 프로젝트·학습\\ 이미지·리소스\\ 카탈로그가\\ 있어야\\ 합니다\\(빠짐:\\ (.+?)\\)\\.\\ 실험\\ 설정\\ 탭에서\\ 지정하세요\\.$",
   "zh": "要作为实际训练作业运行,实验必须包含项目、训练镜像和资源目录(缺少: {0})。请在实验设置选项卡中指定。"
  },
  {
   "en": "To run as a real training job, the experiment needs a project, training image, resource catalog, and script (scriptId) (missing: {0}).",
   "es": "Para ejecutarlo como un trabajo de entrenamiento real, el experimento necesita un proyecto, una imagen de entrenamiento, un catálogo de recursos y un script (scriptId) (falta: {0}).",
   "ja": "実際の学習ジョブとして実行するには、実験にプロジェクト・学習イメージ・リソースカタログとスクリプト(scriptId)が必要です(不足: {0})。",
   "ko": "실제 학습 잡으로 실행하려면 실험에 프로젝트·학습 이미지·리소스 카탈로그와 스크립트(scriptId)가 있어야 합니다(빠짐: {0}).",
   "re": "^실제\\ 학습\\ 잡으로\\ 실행하려면\\ 실험에\\ 프로젝트·학습\\ 이미지·리소스\\ 카탈로그와\\ 스크립트\\(scriptId\\)가\\ 있어야\\ 합니다\\(빠짐:\\ (.+?)\\)\\.$",
   "zh": "要作为实际训练作业运行,实验必须包含项目、训练镜像、资源目录和脚本(scriptId)(缺少: {0})。"
  },
  {
   "en": "Execution '{0}' has no message '{1}'.",
   "es": "La ejecución '{0}' no tiene el mensaje '{1}'.",
   "ja": "実行 '{0}' にメッセージ '{1}' がありません。",
   "ko": "실행 '{0}' 에 메시지 '{1}' 가 없습니다.",
   "re": "^실행\\ '(.+?)'\\ 에\\ 메시지\\ '(.+?)'\\ 가\\ 없습니다\\.$",
   "zh": "执行 '{0}' 中没有消息 '{1}'。"
  },
  {
   "en": "Execution '{0}' was not found.",
   "es": "No se encontró la ejecución '{0}'.",
   "ja": "実行 '{0}' が見つかりません。",
   "ko": "실행 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^실행\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到执行 '{0}'。"
  },
  {
   "en": "Execution '{0}' does not exist.",
   "es": "La ejecución '{0}' no existe.",
   "ja": "実行 '{0}' がありません。",
   "ko": "실행 '{0}' 이(가) 없습니다.",
   "re": "^실행\\ '(.+?)'\\ 이\\(가\\)\\ 없습니다\\.$",
   "zh": "执行 '{0}' 不存在。"
  },
  {
   "en": "Execution '{0}' has not been opened. Open it with PUT first.",
   "es": "La ejecución '{0}' no se ha abierto. Ábrala primero con PUT.",
   "ja": "実行 '{0}' が開かれていません — 先に PUT で開いてください。",
   "ko": "실행 '{0}' 이(가) 열리지 않았습니다 — 먼저 PUT 으로 여세요.",
   "re": "^실행\\ '(.+?)'\\ 이\\(가\\)\\ 열리지\\ 않았습니다\\ —\\ 먼저\\ PUT\\ 으로\\ 여세요\\.$",
   "zh": "执行 '{0}' 尚未打开 — 请先用 PUT 打开。"
  },
  {
   "en": "Could not create the execution Job: {0}",
   "es": "No se pudo crear el Job de ejecución: {0}",
   "ja": "実行 Job を作成できませんでした: {0}",
   "ko": "실행 Job 을 만들지 못했습니다: {0}",
   "re": "^실행\\ Job\\ 을\\ 만들지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法创建执行 Job: {0}"
  },
  {
   "en": "Execution image FROM `{0}` → `{1}`. Whether the {2} manual items (OS packages and executables inside the base) are resolved is checked by the patch build scan. Major versions are not upgraded.",
   "es": "Imagen de ejecución FROM `{0}` → `{1}`. Si los {2} elementos manuales (paquetes del SO y ejecutables dentro de la base) se resuelven se comprobará con el análisis de la compilación del parche. No se actualizan las versiones principales.",
   "ja": "実行イメージ FROM `{0}` → `{1}` — 手動対応項目 {2} 個(OS パッケージ・ベース内の実行ファイル)が解消されるかはパッチビルドのスキャンで確認します。メジャーバージョンは上げません。",
   "ko": "실행 이미지 FROM `{0}` → `{1}` — 수동 항목 {2}개(OS 패키지·베이스 안 실행 파일)가 풀리는지는 패치 빌드 스캔으로 확인합니다. 메이저는 올리지 않습니다.",
   "re": "^실행\\ 이미지\\ FROM\\ `(.+?)`\\ →\\ `(.+?)`\\ —\\ 수동\\ 항목\\ (.+?)개\\(OS\\ 패키지·베이스\\ 안\\ 실행\\ 파일\\)가\\ 풀리는지는\\ 패치\\ 빌드\\ 스캔으로\\ 확인합니다\\.\\ 메이저는\\ 올리지\\ 않습니다\\.$",
   "zh": "执行镜像 FROM `{0}` → `{1}` — {2} 个手动项(OS 包、基础镜像内的可执行文件)是否已解决,将通过补丁构建扫描确认。不会升级主版本。"
  },
  {
   "en": "Execution preparation failed: {0}",
   "es": "Error en la preparación de la ejecución: {0}",
   "ja": "実行の準備に失敗しました: {0}",
   "ko": "실행 준비 실패: {0}",
   "re": "^실행\\ 준비\\ 실패:\\ (.+?)$",
   "zh": "执行准备失败: {0}"
  },
  {
   "en": "Executable file '{0}' was not found.",
   "es": "No se encontró el archivo ejecutable '{0}'.",
   "ja": "実行ファイル '{0}' が見つかりません。",
   "ko": "실행 파일 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^실행\\ 파일\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到可执行文件 '{0}'。"
  },
  {
   "en": "Could not reach the executable file storage: {0}",
   "es": "No se pudo acceder al almacenamiento de archivos ejecutables: {0}",
   "ja": "実行ファイルストレージに接続できませんでした: {0}",
   "ko": "실행 파일 저장소에 닿지 못했습니다: {0}",
   "re": "^실행\\ 파일\\ 저장소에\\ 닿지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法连接到可执行文件存储: {0}"
  },
  {
   "en": "Could not read the executable file: {0}",
   "es": "No se pudo leer el archivo ejecutable: {0}",
   "ja": "実行ファイルを読み取れませんでした: {0}",
   "ko": "실행 파일을 읽지 못했습니다: {0}",
   "re": "^실행\\ 파일을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取可执行文件: {0}"
  },
  {
   "en": "Could not save the executable file: {0}",
   "es": "No se pudo guardar el archivo ejecutable: {0}",
   "ja": "実行ファイルを保存できませんでした: {0}",
   "ko": "실행 파일을 저장하지 못했습니다: {0}",
   "re": "^실행\\ 파일을\\ 저장하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法保存可执行文件: {0}"
  },
  {
   "en": "Failed to start the execution environment: {0}",
   "es": "Error al iniciar el entorno de ejecución: {0}",
   "ja": "実行環境の起動に失敗しました: {0}",
   "ko": "실행 환경 기동 실패: {0}",
   "re": "^실행\\ 환경\\ 기동\\ 실패:\\ (.+?)$",
   "zh": "启动运行环境失败: {0}"
  },
  {
   "en": "Cannot delete experiment '{0}' because other resources reference it.",
   "es": "No se puede eliminar el experimento '{0}' porque hay recursos que lo referencian.",
   "ja": "実験 '{0}' を参照しているリソースがあるため削除できません。",
   "ko": "실험 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^실험\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用实验 '{0}' 的资源，无法删除。"
  },
  {
   "en": "Experiment '{0}' was not found.",
   "es": "No se encontró el experimento '{0}'.",
   "ja": "実験 '{0}' が見つかりません。",
   "ko": "실험 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^실험\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到实验 '{0}'。"
  },
  {
   "en": "This mount path cannot be used: {0}",
   "es": "Esta ruta de montaje no se puede usar: {0}",
   "ja": "使用できないマウントパスです: {0}",
   "ko": "쓸 수 없는 마운트 경로입니다: {0}",
   "re": "^쓸\\ 수\\ 없는\\ 마운트\\ 경로입니다:\\ (.+?)$",
   "zh": "无法使用的挂载路径: {0}"
  },
  {
   "en": "The icon image must be {0}KB or smaller.",
   "es": "La imagen del icono debe ser de {0} KB o menos.",
   "ja": "アイコン画像は {0}KB 以下である必要があります。",
   "ko": "아이콘 이미지는 {0}KB 이하여야 합니다.",
   "re": "^아이콘\\ 이미지는\\ (.+?)KB\\ 이하여야\\ 합니다\\.$",
   "zh": "图标图片必须不超过 {0}KB。"
  },
  {
   "en": "Item '{0}' has no master, so its value cannot be changed.",
   "es": "El elemento '{0}' no tiene master, por lo que no se puede cambiar su valor.",
   "ja": "アイテム '{0}' に master がないため、値を変更できません。",
   "ko": "아이템 '{0}' 에 master 가 없어 값을 변경할 수 없습니다.",
   "re": "^아이템\\ '(.+?)'\\ 에\\ master\\ 가\\ 없어\\ 값을\\ 변경할\\ 수\\ 없습니다\\.$",
   "zh": "条目 '{0}' 没有 master,无法修改其值。"
  },
  {
   "en": "Unknown kid: {0}",
   "es": "kid desconocido: {0}",
   "ja": "不明な kid: {0}",
   "ko": "알 수 없는 kid: {0}",
   "re": "^알\\ 수\\ 없는\\ kid:\\ (.+?)$",
   "zh": "未知的 kid:{0}"
  },
  {
   "en": "Unknown rule type: {0}",
   "es": "Tipo de regla desconocido: {0}",
   "ja": "不明なルールタイプです: {0}",
   "ko": "알 수 없는 규칙 유형입니다: {0}",
   "re": "^알\\ 수\\ 없는\\ 규칙\\ 유형입니다:\\ (.+?)$",
   "zh": "未知的规则类型: {0}"
  },
  {
   "en": "Unknown built-in template: {0}",
   "es": "Plantilla integrada desconocida: {0}",
   "ja": "不明な組み込みテンプレートです: {0}",
   "ko": "알 수 없는 내장 템플릿입니다: {0}",
   "re": "^알\\ 수\\ 없는\\ 내장\\ 템플릿입니다:\\ (.+?)$",
   "zh": "未知的内置模板: {0}"
  },
  {
   "en": "Unknown means: {0}",
   "es": "Medio desconocido: {0}",
   "ja": "不明な手段: {0}",
   "ko": "알 수 없는 수단: {0}",
   "re": "^알\\ 수\\ 없는\\ 수단:\\ (.+?)$",
   "zh": "未知的手段: {0}"
  },
  {
   "en": "Unknown collection method: {0}",
   "es": "Método de recopilación desconocido: {0}",
   "ja": "不明な収集方式: {0}",
   "ko": "알 수 없는 수집 방식: {0}",
   "re": "^알\\ 수\\ 없는\\ 수집\\ 방식:\\ (.+?)$",
   "zh": "未知的采集方式: {0}"
  },
  {
   "en": "Unknown simulator type: {0}",
   "es": "Tipo de simulador desconocido: {0}",
   "ja": "不明なシミュレーター種別です: {0}",
   "ko": "알 수 없는 시뮬레이터 종류입니다: {0}",
   "re": "^알\\ 수\\ 없는\\ 시뮬레이터\\ 종류입니다:\\ (.+?)$",
   "zh": "未知的模拟器类型: {0}"
  },
  {
   "en": "Unknown field: {0}",
   "es": "Hay un campo desconocido: {0}",
   "ja": "不明なフィールドがあります: {0}",
   "ko": "알 수 없는 필드가 있습니다: {0}",
   "re": "^알\\ 수\\ 없는\\ 필드가\\ 있습니다:\\ (.+?)$",
   "zh": "存在未知字段: {0}"
  },
  {
   "en": "Unknown item: {0} (allowed: {1})",
   "es": "Elemento desconocido: {0} (permitidos: {1})",
   "ja": "不明な項目です: {0}(許可: {1})",
   "ko": "알 수 없는 항목: {0} (허용: {1})",
   "re": "^알\\ 수\\ 없는\\ 항목:\\ (.+?)\\ \\(허용:\\ (.+?)\\)$",
   "zh": "未知项目:{0}(允许:{1})"
  },
  {
   "en": "Form input value '{0}' was not found.",
   "es": "No se encontró el valor de entrada del formulario '{0}'.",
   "ja": "フォームの入力値 '{0}' が見つかりません。",
   "ko": "양식 입력값 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^양식\\ 입력값\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到表单输入值 '{0}'。"
  },
  {
   "en": "Failed to create the upload URL: {0}",
   "es": "No se pudo crear la URL de carga: {0}",
   "ja": "アップロードURLを作成できませんでした: {0}",
   "ko": "업로드 URL 을 만들지 못했습니다: {0}",
   "re": "^업로드\\ URL\\ 을\\ 만들지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法创建上传 URL:{0}"
  },
  {
   "en": "Upload failed: {0}",
   "es": "Error al cargar: {0}",
   "ja": "アップロードに失敗しました: {0}",
   "ko": "업로드 실패: {0}",
   "re": "^업로드\\ 실패:\\ (.+?)$",
   "zh": "上传失败:{0}"
  },
  {
   "en": "The uploaded size ({0} bytes) differs from the sent size ({1} bytes).",
   "es": "El tamaño cargado ({0} bytes) no coincide con el tamaño enviado ({1} bytes).",
   "ja": "アップロードされたサイズ({0} bytes)が送信サイズ({1} bytes)と異なります。",
   "ko": "업로드된 크기({0} bytes)가 보낸 크기({1} bytes)와 다릅니다.",
   "re": "^업로드된\\ 크기\\((.+?)\\ bytes\\)가\\ 보낸\\ 크기\\((.+?)\\ bytes\\)와\\ 다릅니다\\.$",
   "zh": "已上传的大小({0} bytes)与发送的大小({1} bytes)不一致。"
  },
  {
   "en": "The uploaded file was not found: {0}",
   "es": "No se encontró el archivo cargado: {0}",
   "ja": "アップロードされたファイルが見つかりません: {0}",
   "ko": "업로드된 파일을 찾을 수 없습니다: {0}",
   "re": "^업로드된\\ 파일을\\ 찾을\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "未找到已上传的文件:{0}"
  },
  {
   "en": "Only users who can manage agent '{0}' can issue a delegation token.",
   "es": "Solo los usuarios que pueden administrar el agente '{0}' pueden emitir un token de delegación.",
   "ja": "エージェント '{0}' を管理できるユーザーのみ委任トークンを発行できます。",
   "ko": "에이전트 '{0}' 를 관리할 수 있는 사용자만 위임 토큰을 발급할 수 있습니다.",
   "re": "^에이전트\\ '(.+?)'\\ 를\\ 관리할\\ 수\\ 있는\\ 사용자만\\ 위임\\ 토큰을\\ 발급할\\ 수\\ 있습니다\\.$",
   "zh": "只有能够管理智能体 '{0}' 的用户才能签发委托令牌。"
  },
  {
   "en": "Agent '{0}' has no linked model serving.",
   "es": "El agente '{0}' no tiene un servicio de modelo vinculado.",
   "ja": "エージェント '{0}' に接続されたモデルサービングがありません。",
   "ko": "에이전트 '{0}' 에 연결된 모델서빙이 없습니다.",
   "re": "^에이전트\\ '(.+?)'\\ 에\\ 연결된\\ 모델서빙이\\ 없습니다\\.$",
   "zh": "智能体 '{0}' 没有关联的模型服务。"
  },
  {
   "en": "Agent '{0}' has no linked model serving. Select a model serving in the Configuration tab.",
   "es": "El agente '{0}' no tiene un servicio de modelo vinculado. Seleccione un servicio de modelo en la pestaña Configuración.",
   "ja": "エージェント '{0}' に接続されたモデルサービングがありません。構成タブでモデルサービングを選択してください。",
   "ko": "에이전트 '{0}' 에 연결된 모델서빙이 없습니다. 구성 탭에서 모델서빙을 선택하세요.",
   "re": "^에이전트\\ '(.+?)'\\ 에\\ 연결된\\ 모델서빙이\\ 없습니다\\.\\ 구성\\ 탭에서\\ 모델서빙을\\ 선택하세요\\.$",
   "zh": "智能体 '{0}' 没有关联的模型服务。请在“配置”选项卡中选择模型服务。"
  },
  {
   "en": "Agent '{0}' was not found.",
   "es": "No se encontró el agente '{0}'.",
   "ja": "エージェント '{0}' が見つかりません。",
   "ko": "에이전트 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^에이전트\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到智能体 '{0}'。"
  },
  {
   "en": "Agent '{0}' is in {1} state and cannot be used for: {2}.",
   "es": "El agente '{0}' está en estado {1} y no se puede realizar la acción: {2}.",
   "ja": "エージェント '{0}' は {1} 状態のため、次の操作はできません: {2}。",
   "ko": "에이전트 '{0}' 이(가) {1} 상태라 {2}할 수 없습니다.",
   "re": "^에이전트\\ '(.+?)'\\ 이\\(가\\)\\ (.+?)\\ 상태라\\ (.+?)할\\ 수\\ 없습니다\\.$",
   "zh": "智能体 '{0}' 处于 {1} 状态,无法执行以下操作:{2}。"
  },
  {
   "en": "Agent '{0}' is in {1} state and cannot chat.",
   "es": "El agente '{0}' está en estado {1} y no puede chatear.",
   "ja": "エージェント '{0}' は {1} 状態のためチャットできません。",
   "ko": "에이전트 '{0}' 이(가) {1} 상태라 채팅할 수 없습니다.",
   "re": "^에이전트\\ '(.+?)'\\ 이\\(가\\)\\ (.+?)\\ 상태라\\ 채팅할\\ 수\\ 없습니다\\.$",
   "zh": "智能体 '{0}' 处于 {1} 状态,无法聊天。"
  },
  {
   "en": "Agent '{0}' is in {1} state and cannot be evaluated.",
   "es": "El agente '{0}' está en estado {1} y no se puede evaluar.",
   "ja": "エージェント '{0}' は {1} 状態のため評価できません。",
   "ko": "에이전트 '{0}' 이(가) {1} 상태라 평가할 수 없습니다.",
   "re": "^에이전트\\ '(.+?)'\\ 이\\(가\\)\\ (.+?)\\ 상태라\\ 평가할\\ 수\\ 없습니다\\.$",
   "zh": "智能体 '{0}' 处于 {1} 状态,无法评估。"
  },
  {
   "en": "The agent key is invalid or duplicated: {0}",
   "es": "La clave (key) del agente no es válida o está duplicada: {0}",
   "ja": "エージェント key が正しくないか重複しています: {0}",
   "ko": "에이전트 key 가 올바르지 않거나 겹칩니다: {0}",
   "re": "^에이전트\\ key\\ 가\\ 올바르지\\ 않거나\\ 겹칩니다:\\ (.+?)$",
   "zh": "智能体 key 无效或重复:{0}"
  },
  {
   "en": "Cannot connect to the agent runtime: {0}",
   "es": "No se puede conectar con el runtime del agente: {0}",
   "ja": "エージェントランタイムに接続できません: {0}",
   "ko": "에이전트 런타임에 연결할 수 없습니다: {0}",
   "re": "^에이전트\\ 런타임에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到智能体运行时:{0}"
  },
  {
   "en": "Cannot create the agent runtime: {0}",
   "es": "No se puede crear el runtime del agente: {0}",
   "ja": "エージェントランタイムを作成できません: {0}",
   "ko": "에이전트 런타임을 만들 수 없습니다: {0}",
   "re": "^에이전트\\ 런타임을\\ 만들\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法创建智能体运行时:{0}"
  },
  {
   "en": "The agent list must contain 1 to {0} agents.",
   "es": "La lista de agentes debe contener entre 1 y {0} agentes.",
   "ja": "エージェント一覧には1~{0}個のエージェントが必要です。",
   "ko": "에이전트 목록에는 에이전트가 1 ~ {0}개 있어야 합니다.",
   "re": "^에이전트\\ 목록에는\\ 에이전트가\\ 1\\ \\~\\ (.+?)개\\ 있어야\\ 합니다\\.$",
   "zh": "智能体列表中必须包含 1 到 {0} 个智能体。"
  },
  {
   "en": "The agent is in {0} state and cannot be evaluated.",
   "es": "El agente está en estado {0} y no se puede evaluar.",
   "ja": "エージェントが {0} 状態のため評価できません。",
   "ko": "에이전트가 {0} 상태라 평가할 수 없습니다.",
   "re": "^에이전트가\\ (.+?)\\ 상태라\\ 평가할\\ 수\\ 없습니다\\.$",
   "zh": "智能体处于 {0} 状态,无法评估。"
  },
  {
   "en": "Failed to look up role '{0}' ({1})",
   "es": "Error al consultar el rol '{0}' ({1})",
   "ja": "ロール '{0}' の取得に失敗しました({1})",
   "ko": "역할 '{0}' 조회 실패({1})",
   "re": "^역할\\ '(.+?)'\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询角色 '{0}' 失败({1})"
  },
  {
   "en": "Role assignment failed ({0}): {1}",
   "es": "Error al asignar el rol ({0}): {1}",
   "ja": "ロールの割り当てに失敗しました({0}): {1}",
   "ko": "역할 배정 실패({0}): {1}",
   "re": "^역할\\ 배정\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "角色分配失败({0}):{1}"
  },
  {
   "en": "Connection failed {0}: {1}",
   "es": "Error de conexión {0}: {1}",
   "ja": "接続に失敗しました {0}: {1}",
   "ko": "연결 실패 {0}: {1}",
   "re": "^연결\\ 실패\\ (.+?):\\ (.+?)$",
   "zh": "连接失败 {0}:{1}"
  },
  {
   "en": "The linked model serving '{0}' was not found. Select it again in the configuration.",
   "es": "No se encontró el servicio de modelo vinculado '{0}'. Selecciónelo de nuevo en la configuración.",
   "ja": "接続されたモデルサービング '{0}' が見つかりません。構成で選び直してください。",
   "ko": "연결된 모델서빙 '{0}' 을(를) 찾을 수 없습니다. 구성에서 다시 선택하세요.",
   "re": "^연결된\\ 모델서빙\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.\\ 구성에서\\ 다시\\ 선택하세요\\.$",
   "zh": "未找到关联的模型服务 '{0}'。请在配置中重新选择。"
  },
  {
   "en": "Not run because the linked volume could not be attached: {0}",
   "es": "No se ejecutó porque no se pudo montar el volumen vinculado: {0}",
   "ja": "接続したボリュームをマウントできないため、実行しませんでした: {0}",
   "ko": "연결한 볼륨을 붙일 수 없어 실행하지 않았습니다: {0}",
   "re": "^연결한\\ 볼륨을\\ 붙일\\ 수\\ 없어\\ 실행하지\\ 않았습니다:\\ (.+?)$",
   "zh": "由于无法挂载所连接的卷,未执行:{0}"
  },
  {
   "en": "No more than {0} volumes can be attached.",
   "es": "No se pueden vincular más de {0} volúmenes.",
   "ja": "接続できるボリュームは {0} 個までです。",
   "ko": "연결할 볼륨은 {0}개를 넘을 수 없습니다.",
   "re": "^연결할\\ 볼륨은\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "可连接的卷不能超过 {0} 个。"
  },
  {
   "en": "Object storage error ({0}) — check the bucket, key, and credentials.",
   "es": "Error de almacenamiento de objetos ({0}): compruebe el bucket, la clave y las credenciales.",
   "ja": "オブジェクトストレージエラー({0}) — バケット/キー/認証情報を確認してください。",
   "ko": "오브젝트 스토리지 오류({0}) — 버킷/키/자격 증명을 확인하세요.",
   "re": "^오브젝트\\ 스토리지\\ 오류\\((.+?)\\)\\ —\\ 버킷/키/자격\\ 증명을\\ 확인하세요\\.$",
   "zh": "对象存储错误({0})— 请检查存储桶/密钥/凭据。"
  },
  {
   "en": "Failed to connect to object storage: {0}",
   "es": "Error al conectar con el almacenamiento de objetos: {0}",
   "ja": "オブジェクトストレージへの接続に失敗しました: {0}",
   "ko": "오브젝트 스토리지 접속 실패: {0}",
   "re": "^오브젝트\\ 스토리지\\ 접속\\ 실패:\\ (.+?)$",
   "zh": "连接对象存储失败:{0}"
  },
  {
   "en": "Failed to create the offline store bucket: {0}",
   "es": "No se pudo crear el bucket del almacén sin conexión: {0}",
   "ja": "オフラインストアのバケットを作成できませんでした: {0}",
   "ko": "오프라인 저장소 버킷을 만들지 못했습니다: {0}",
   "re": "^오프라인\\ 저장소\\ 버킷을\\ 만들지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法创建离线存储桶:{0}"
  },
  {
   "en": "Failed to write to the offline store ({0}): {1}",
   "es": "No se pudo escribir en el almacén sin conexión ({0}): {1}",
   "ja": "オフラインストアに書き込めませんでした({0}): {1}",
   "ko": "오프라인 저장소에 쓰지 못했습니다({0}): {1}",
   "re": "^오프라인\\ 저장소에\\ 쓰지\\ 못했습니다\\((.+?)\\):\\ (.+?)$",
   "zh": "无法写入离线存储({0}):{1}"
  },
  {
   "en": "Failed to read from the offline store ({0}): {1}",
   "es": "No se pudo leer del almacén sin conexión ({0}): {1}",
   "ja": "オフラインストアから読み取れませんでした({0}): {1}",
   "ko": "오프라인 저장소에서 읽지 못했습니다({0}): {1}",
   "re": "^오프라인\\ 저장소에서\\ 읽지\\ 못했습니다\\((.+?)\\):\\ (.+?)$",
   "zh": "无法从离线存储读取({0}):{1}"
  },
  {
   "en": "Failed to read the online store: {0}",
   "es": "No se pudo leer el almacén en línea: {0}",
   "ja": "オンラインストアを読み取れませんでした: {0}",
   "ko": "온라인 저장소를 읽지 못했습니다: {0}",
   "re": "^온라인\\ 저장소를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取在线存储:{0}"
  },
  {
   "en": "Failed to write to the online store: {0}",
   "es": "No se pudo escribir en el almacén en línea: {0}",
   "ja": "オンラインストアに書き込めませんでした: {0}",
   "ko": "온라인 저장소에 쓰지 못했습니다: {0}",
   "re": "^온라인\\ 저장소에\\ 쓰지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法写入在线存储:{0}"
  },
  {
   "en": "{0} cannot be set for external model serving.",
   "es": "No se puede establecer {0} para un servicio de modelo externo.",
   "ja": "外部モデルサービングには {0} を設定できません。",
   "ko": "외부 모델 서빙에는 {0} 를 설정할 수 없습니다.",
   "re": "^외부\\ 모델\\ 서빙에는\\ (.+?)\\ 를\\ 설정할\\ 수\\ 없습니다\\.$",
   "zh": "外部模型服务不能设置 {0}。"
  },
  {
   "en": "External service information {0} cannot be changed after registration — only the model (model) and key (keyMode · apiKey) can be changed.",
   "es": "La información del servicio externo {0} no se puede cambiar tras el registro: solo se pueden cambiar el modelo (model) y la clave (keyMode · apiKey).",
   "ja": "外部サービス情報 {0} は登録後に変更できません — モデル(model)とキー(keyMode · apiKey)のみ変更できます。",
   "ko": "외부 서비스 정보 {0} 는 등록 후 변경할 수 없습니다 — 모델(model)과 키(keyMode · apiKey)만 바꿀 수 있습니다.",
   "re": "^외부\\ 서비스\\ 정보\\ (.+?)\\ 는\\ 등록\\ 후\\ 변경할\\ 수\\ 없습니다\\ —\\ 모델\\(model\\)과\\ 키\\(keyMode\\ ·\\ apiKey\\)만\\ 바꿀\\ 수\\ 있습니다\\.$",
   "zh": "外部服务信息 {0} 注册后无法更改 — 只能更改模型(model)和密钥(keyMode · apiKey)。"
  },
  {
   "en": "External service call failed: {0}",
   "es": "Error al llamar al servicio externo: {0}",
   "ja": "外部サービスの呼び出しに失敗しました: {0}",
   "ko": "외부 서비스 호출 실패: {0}",
   "re": "^외부\\ 서비스\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "调用外部服务失败:{0}"
  },
  {
   "en": "External agent '{0}/{1}' is not registered.",
   "es": "El agente externo '{0}/{1}' no está registrado.",
   "ja": "外部エージェント '{0}/{1}' は登録されていません。",
   "ko": "외부 에이전트 '{0}/{1}' 가 등록되지 않았습니다.",
   "re": "^외부\\ 에이전트\\ '(.+?)/(.+?)'\\ 가\\ 등록되지\\ 않았습니다\\.$",
   "zh": "外部智能体 '{0}/{1}' 未注册。"
  },
  {
   "en": "The external agent ({0}) cannot be {1} — it runs in that system.",
   "es": "El agente externo ({0}) no se puede {1}: se ejecuta en ese sistema.",
   "ja": "外部エージェント({0})は {1} できません — そのシステム上で動作しています。",
   "ko": "외부 에이전트({0})는 {1} 할 수 없습니다 — 그 시스템에서 돈다.",
   "re": "^외부\\ 에이전트\\((.+?)\\)는\\ (.+?)\\ 할\\ 수\\ 없습니다\\ —\\ 그\\ 시스템에서\\ 돈다\\.$",
   "zh": "外部智能体({0})无法{1} — 它运行在该系统中。"
  },
  {
   "en": "External repositories cannot be analyzed automatically: {0}",
   "es": "Los repositorios externos no se pueden analizar automáticamente: {0}",
   "ja": "外部リポジトリは自動分析できません: {0}",
   "ko": "외부 저장소는 자동 분석할 수 없습니다: {0}",
   "re": "^외부\\ 저장소는\\ 자동\\ 분석할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法自动分析外部仓库:{0}"
  },
  {
   "en": "Failed to register the external access route: {0}",
   "es": "No se pudo registrar la ruta de acceso externo: {0}",
   "ja": "外部アクセスルートを登録できませんでした: {0}",
   "ko": "외부 접속 라우트를 등록하지 못했습니다: {0}",
   "re": "^외부\\ 접속\\ 라우트를\\ 등록하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法注册外部访问路由:{0}"
  },
  {
   "en": "Failed to delete the external access route: {0}",
   "es": "No se pudo eliminar la ruta de acceso externo: {0}",
   "ja": "外部アクセスルートを削除できませんでした: {0}",
   "ko": "외부 접속 라우트를 지우지 못했습니다: {0}",
   "re": "^외부\\ 접속\\ 라우트를\\ 지우지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法删除外部访问路由:{0}"
  },
  {
   "en": "The requested size {0}GB exceeds the remaining project Storage quota of {1}GB.",
   "es": "El tamaño solicitado de {0}GB supera la cuota restante de Storage del proyecto, {1}GB.",
   "ja": "要求サイズ {0}GB がプロジェクトの Storage クォータ残量 {1}GB を超えています。",
   "ko": "요청 크기 {0}GB 가 프로젝트 Storage 쿼터 잔여량 {1}GB 를 초과합니다.",
   "re": "^요청\\ 크기\\ (.+?)GB\\ 가\\ 프로젝트\\ Storage\\ 쿼터\\ 잔여량\\ (.+?)GB\\ 를\\ 초과합니다\\.$",
   "zh": "请求的大小 {0}GB 超过了项目 Storage 配额的剩余量 {1}GB。"
  },
  {
   "en": "Workspace '{0}' cannot be deleted because resources reference it.",
   "es": "No se puede eliminar el espacio de trabajo '{0}' porque hay recursos que lo referencian.",
   "ja": "ワークスペース '{0}' を参照するリソースがあるため削除できません。",
   "ko": "워크스페이스 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^워크스페이스\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用工作区 '{0}' 的资源,无法删除。"
  },
  {
   "en": "Workspace '{0}' was not found.",
   "es": "No se encontró el espacio de trabajo '{0}'.",
   "ja": "ワークスペース '{0}' が見つかりません。",
   "ko": "워크스페이스 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^워크스페이스\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到工作区 '{0}'。"
  },
  {
   "en": "Failed to create the workspace: {0}",
   "es": "Error al crear el espacio de trabajo: {0}",
   "ja": "ワークスペースの作成に失敗しました: {0}",
   "ko": "워크스페이스 생성에 실패했습니다: {0}",
   "re": "^워크스페이스\\ 생성에\\ 실패했습니다:\\ (.+?)$",
   "zh": "创建工作区失败:{0}"
  },
  {
   "en": "Failed to start the workspace: {0}",
   "es": "Error al iniciar el espacio de trabajo: {0}",
   "ja": "ワークスペースの起動に失敗しました: {0}",
   "ko": "워크스페이스 시작에 실패했습니다: {0}",
   "re": "^워크스페이스\\ 시작에\\ 실패했습니다:\\ (.+?)$",
   "zh": "启动工作区失败:{0}"
  },
  {
   "en": "Failed to stop the workspace: {0}",
   "es": "Error al detener el espacio de trabajo: {0}",
   "ja": "ワークスペースの停止に失敗しました: {0}",
   "ko": "워크스페이스 중지에 실패했습니다: {0}",
   "re": "^워크스페이스\\ 중지에\\ 실패했습니다:\\ (.+?)$",
   "zh": "停止工作区失败:{0}"
  },
  {
   "en": "The workspace cannot be deleted because it is in '{0}' state.",
   "es": "No se puede eliminar el espacio de trabajo porque está en estado '{0}'.",
   "ja": "ワークスペースが '{0}' 状態のため削除できません。",
   "ko": "워크스페이스가 '{0}' 상태라 삭제할 수 없습니다.",
   "re": "^워크스페이스가\\ '(.+?)'\\ 상태라\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "工作区处于 '{0}' 状态,无法删除。"
  },
  {
   "en": "The workspace cannot be modified because it is in '{0}' state.",
   "es": "No se puede modificar el espacio de trabajo porque está en estado '{0}'.",
   "ja": "ワークスペースが '{0}' 状態のため変更できません。",
   "ko": "워크스페이스가 '{0}' 상태라 수정할 수 없습니다.",
   "re": "^워크스페이스가\\ '(.+?)'\\ 상태라\\ 수정할\\ 수\\ 없습니다\\.$",
   "zh": "工作区处于 '{0}' 状态,无法修改。"
  },
  {
   "en": "Failed to read the workspace's installation list: {0}",
   "es": "No se pudo leer la lista de instalación del espacio de trabajo: {0}",
   "ja": "ワークスペースのインストール一覧を読み取れませんでした: {0}",
   "ko": "워크스페이스의 설치 목록을 읽지 못했습니다: {0}",
   "re": "^워크스페이스의\\ 설치\\ 목록을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取工作区的安装列表:{0}"
  },
  {
   "en": "A workflow cannot exceed {0} bytes.",
   "es": "Un flujo de trabajo no puede superar {0} bytes.",
   "ja": "ワークフローは {0} バイトを超えることはできません。",
   "ko": "워크플로는 {0} 바이트를 넘을 수 없습니다.",
   "re": "^워크플로는\\ (.+?)\\ 바이트를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "工作流不能超过 {0} 字节。"
  },
  {
   "en": "Failed to read the workflow: {0}",
   "es": "No se pudo leer el flujo de trabajo: {0}",
   "ja": "ワークフローを読み取れませんでした: {0}",
   "ko": "워크플로를 읽지 못했습니다: {0}",
   "re": "^워크플로를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取工作流:{0}"
  },
  {
   "en": "Failed to save the workflow: {0}",
   "es": "No se pudo guardar el flujo de trabajo: {0}",
   "ja": "ワークフローを保存できませんでした: {0}",
   "ko": "워크플로를 저장하지 못했습니다: {0}",
   "re": "^워크플로를\\ 저장하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法保存工作流:{0}"
  },
  {
   "en": "Workflow '{0}' is paused and cannot be triggered.",
   "es": "El flujo de trabajo '{0}' está en estado pause y no se puede activar (Trigger).",
   "ja": "ワークフロー '{0}' は pause 状態のため Trigger できません。",
   "ko": "워크플로우 '{0}' 은(는) pause 상태라 Trigger 할 수 없습니다.",
   "re": "^워크플로우\\ '(.+?)'\\ 은\\(는\\)\\ pause\\ 상태라\\ Trigger\\ 할\\ 수\\ 없습니다\\.$",
   "zh": "工作流 '{0}' 处于 pause 状态,无法 Trigger。"
  },
  {
   "en": "Workflow '{0}' cannot be deleted because resources reference it.",
   "es": "No se puede eliminar el flujo de trabajo '{0}' porque hay recursos que lo referencian.",
   "ja": "ワークフロー '{0}' を参照するリソースがあるため削除できません。",
   "ko": "워크플로우 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^워크플로우\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用工作流 '{0}' 的资源,无法删除。"
  },
  {
   "en": "Workflow '{0}' was not found.",
   "es": "No se encontró el flujo de trabajo '{0}'.",
   "ja": "ワークフロー '{0}' が見つかりません。",
   "ko": "워크플로우 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^워크플로우\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到工作流 '{0}'。"
  },
  {
   "en": "Cannot be deleted because it is used by a workflow: {0}",
   "es": "No se puede eliminar porque se usa en un flujo de trabajo: {0}",
   "ja": "ワークフローで使用中のため削除できません: {0}",
   "ko": "워크플로우에서 사용 중이라 삭제할 수 없습니다: {0}",
   "re": "^워크플로우에서\\ 사용\\ 중이라\\ 삭제할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "正被工作流使用,无法删除:{0}"
  },
  {
   "en": "The remote source repository name is invalid: {0}",
   "es": "El nombre del repositorio de origen remoto no es válido: {0}",
   "ja": "リモートソースリポジトリ名が正しくありません: {0}",
   "ko": "원격 소스 저장소 이름이 올바르지 않습니다: {0}",
   "re": "^원격\\ 소스\\ 저장소\\ 이름이\\ 올바르지\\ 않습니다:\\ (.+?)$",
   "zh": "远程源仓库名称无效:{0}"
  },
  {
   "en": "Cannot read the source file: {0}",
   "es": "No se puede leer el archivo original: {0}",
   "ja": "原文ファイルを読み取れません: {0}",
   "ko": "원문 파일을 읽을 수 없습니다: {0}",
   "re": "^원문\\ 파일을\\ 읽을\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法读取原文文件:{0}"
  },
  {
   "en": "Failed to clone the source repository: {0}",
   "es": "No se pudo clonar el repositorio de origen: {0}",
   "ja": "元のリポジトリを複製できませんでした: {0}",
   "ko": "원본 저장소를 복제하지 못했습니다: {0}",
   "re": "^원본\\ 저장소를\\ 복제하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法克隆源仓库:{0}"
  },
  {
   "en": "Failed to sync with the source repository: {0}",
   "es": "No se pudo sincronizar con el repositorio de origen: {0}",
   "ja": "元のリポジトリと同期できませんでした: {0}",
   "ko": "원본 저장소와 동기화하지 못했습니다: {0}",
   "re": "^원본\\ 저장소와\\ 동기화하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法与源仓库同步:{0}"
  },
  {
   "en": "The total size of source files ({0}MB) exceeds the limit ({1}MB).",
   "es": "El tamaño total de los archivos de origen ({0}MB) supera el límite ({1}MB).",
   "ja": "元ファイルの合計サイズ({0}MB)が上限({1}MB)を超えています。",
   "ko": "원천 파일 합계({0}MB)가 상한({1}MB)을 넘습니다.",
   "re": "^원천\\ 파일\\ 합계\\((.+?)MB\\)가\\ 상한\\((.+?)MB\\)을\\ 넘습니다\\.$",
   "zh": "源文件总大小({0}MB)超过上限({1}MB)。"
  },
  {
   "en": "Source file formats are mixed ({0}) — select a single format using the file path (glob).",
   "es": "Los formatos de los archivos de origen están mezclados ({0}): elija un solo formato mediante la ruta de archivo (glob).",
   "ja": "元ファイルの形式が混在しています({0}) — ファイルパス(glob)で1つの形式のみ選択してください。",
   "ko": "원천 파일 형식이 섞여 있습니다({0}) — 파일 경로(glob)로 한 형식만 고르세요.",
   "re": "^원천\\ 파일\\ 형식이\\ 섞여\\ 있습니다\\((.+?)\\)\\ —\\ 파일\\ 경로\\(glob\\)로\\ 한\\ 형식만\\ 고르세요\\.$",
   "zh": "源文件格式混杂({0})— 请通过文件路径(glob)只选择一种格式。"
  },
  {
   "en": "Failed to read the source file: {0}",
   "es": "No se pudo leer el archivo de origen: {0}",
   "ja": "元ファイルを読み取れませんでした: {0}",
   "ko": "원천 파일을 읽지 못했습니다: {0}",
   "re": "^원천\\ 파일을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取源文件:{0}"
  },
  {
   "en": "There are {0} source files, exceeding the limit ({1}) — narrow the file path.",
   "es": "Hay {0} archivos de origen, lo que supera el límite ({1}): restrinja la ruta de archivo.",
   "ja": "元ファイルが {0} 個で上限({1})を超えています — ファイルパスを絞り込んでください。",
   "ko": "원천 파일이 {0}개로 상한({1})을 넘습니다 — 파일 경로를 좁히세요.",
   "re": "^원천\\ 파일이\\ (.+?)개로\\ 상한\\((.+?)\\)을\\ 넘습니다\\ —\\ 파일\\ 경로를\\ 좁히세요\\.$",
   "zh": "源文件有 {0} 个,超过上限({1})— 请缩小文件路径范围。"
  },
  {
   "en": "The source file exceeds the limit ({0}MB) — narrow the file path.",
   "es": "El archivo de origen supera el límite ({0}MB): restrinja la ruta de archivo.",
   "ja": "元ファイルが上限({0}MB)を超えています — ファイルパスを絞り込んでください。",
   "ko": "원천 파일이 상한({0}MB)을 넘습니다 — 파일 경로를 좁히세요.",
   "re": "^원천\\ 파일이\\ 상한\\((.+?)MB\\)을\\ 넘습니다\\ —\\ 파일\\ 경로를\\ 좁히세요\\.$",
   "zh": "源文件超过上限({0}MB)— 请缩小文件路径范围。"
  },
  {
   "en": "The monthly token limit cannot exceed the platform maximum ({0}).",
   "es": "El límite mensual de tokens no puede superar el máximo de la plataforma ({0}).",
   "ja": "月間トークン上限はプラットフォームの上限({0})を超えることはできません。",
   "ko": "월 토큰 한도는 플랫폼 상한({0})을 넘을 수 없습니다.",
   "re": "^월\\ 토큰\\ 한도는\\ 플랫폼\\ 상한\\((.+?)\\)을\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "每月令牌上限不能超过平台上限({0})。"
  },
  {
   "en": "Widget layout '{0}' was not found.",
   "es": "No se encontró el diseño de widgets '{0}'.",
   "ja": "ウィジェットレイアウト '{0}' が見つかりません。",
   "ko": "위젯 배치 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^위젯\\ 배치\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到小部件布局 '{0}'。"
  },
  {
   "en": "Widget type '{0}' does not exist.",
   "es": "El tipo de widget '{0}' no existe.",
   "ja": "ウィジェットタイプ '{0}' は存在しません。",
   "ko": "위젯 유형 '{0}' 은(는) 존재하지 않습니다.",
   "re": "^위젯\\ 유형\\ '(.+?)'\\ 은\\(는\\)\\ 존재하지\\ 않습니다\\.$",
   "zh": "小部件类型 '{0}' 不存在。"
  },
  {
   "en": "This API key cannot call '{0}'.",
   "es": "Esta clave de API no puede llamar a '{0}'.",
   "ja": "このAPIキーでは '{0}' を呼び出せません。",
   "ko": "이 API 키로는 '{0}' 을(를) 부를 수 없습니다.",
   "re": "^이\\ API\\ 키로는\\ '(.+?)'\\ 을\\(를\\)\\ 부를\\ 수\\ 없습니다\\.$",
   "zh": "此 API 密钥无法调用 '{0}'。"
  },
  {
   "en": "Required inputs for the {0} workflow in this approval line are missing: ",
   "es": "Faltan las entradas obligatorias del flujo de trabajo {0} en esta línea de aprobación: ",
   "ja": "この承認ラインの {0} ワークフローの必須入力値が不足しています: ",
   "ko": "이 결재선의 {0} 워크플로우 필수 입력값이 빠졌습니다: ",
   "re": "^이\\ 결재선의\\ (.+?)\\ 워크플로우\\ 필수\\ 입력값이\\ 빠졌습니다:\\ $",
   "zh": "此审批流程中 {0} 工作流的必填输入值缺失:"
  },
  {
   "en": "This namespace has {0} volume(s), so it cannot be unregistered. Delete the volumes first.",
   "es": "Este espacio de nombres tiene {0} volúmenes, por lo que no se puede anular su registro. Elimine primero los volúmenes.",
   "ja": "このネームスペースにボリュームが {0} 個あるため、登録を解除できません。先にボリュームを削除してください。",
   "ko": "이 네임스페이스에 볼륨이 {0}개 있어 등록을 해제할 수 없습니다. 볼륨을 먼저 삭제하세요.",
   "re": "^이\\ 네임스페이스에\\ 볼륨이\\ (.+?)개\\ 있어\\ 등록을\\ 해제할\\ 수\\ 없습니다\\.\\ 볼륨을\\ 먼저\\ 삭제하세요\\.$",
   "zh": "此命名空间中有 {0} 个卷,无法取消注册。请先删除这些卷。"
  },
  {
   "en": "This namespace has {0} volume(s), so volume permissions cannot be turned off.",
   "es": "Este espacio de nombres tiene {0} volúmenes, por lo que no se pueden desactivar los permisos de volumen.",
   "ja": "このネームスペースにボリュームが {0} 個あるため、ボリューム権限をオフにできません。",
   "ko": "이 네임스페이스에 볼륨이 {0}개 있어 볼륨 권한을 끌 수 없습니다.",
   "re": "^이\\ 네임스페이스에\\ 볼륨이\\ (.+?)개\\ 있어\\ 볼륨\\ 권한을\\ 끌\\ 수\\ 없습니다\\.$",
   "zh": "此命名空间中有 {0} 个卷,无法关闭卷权限。"
  },
  {
   "en": "You do not have permission to view the contents of this dataset ({0}) — ask the owner for view access.",
   "es": "No tiene permiso para ver el contenido de este conjunto de datos ({0}): solicite acceso de lectura al propietario.",
   "ja": "このデータセット({0})の内容を閲覧する権限がありません — 所有者に閲覧権限を依頼してください。",
   "ko": "이 데이터셋({0})의 내용을 볼 권한이 없습니다 — 소유자에게 열람 권한을 요청하세요.",
   "re": "^이\\ 데이터셋\\((.+?)\\)의\\ 내용을\\ 볼\\ 권한이\\ 없습니다\\ —\\ 소유자에게\\ 열람\\ 권한을\\ 요청하세요\\.$",
   "zh": "您无权查看此数据集({0})的内容 — 请向所有者申请查看权限。"
  },
  {
   "en": "This serving has no '{0}' LoRA adapter (available: {1}).",
   "es": "Este servicio no tiene el adaptador LoRA '{0}' (disponibles: {1}).",
   "ja": "このサービングに '{0}' LoRAアダプターはありません(利用可能: {1})。",
   "ko": "이 서빙에 '{0}' LoRA 어댑터가 없습니다(사용 가능: {1}).",
   "re": "^이\\ 서빙에\\ '(.+?)'\\ LoRA\\ 어댑터가\\ 없습니다\\(사용\\ 가능:\\ (.+?)\\)\\.$",
   "zh": "此服务没有 '{0}' LoRA 适配器(可用:{1})。"
  },
  {
   "en": "This serving is not allowed to use external LLM routing — ask an administrator to allow it (permission {0}).",
   "es": "Este servicio no tiene permitido el enrutamiento a LLM externos: solicite autorización a un administrador (permiso {0}).",
   "ja": "このサービングは外部LLMルーティングが許可されていません — 管理者に許可を依頼してください(権限 {0})。",
   "ko": "이 서빙은 외부 LLM 라우팅이 허용되지 않았습니다 — 관리자에게 허용을 요청하세요 (권한 {0}).",
   "re": "^이\\ 서빙은\\ 외부\\ LLM\\ 라우팅이\\ 허용되지\\ 않았습니다\\ —\\ 관리자에게\\ 허용을\\ 요청하세요\\ \\(권한\\ (.+?)\\)\\.$",
   "zh": "此服务未被允许使用外部 LLM 路由 — 请向管理员申请允许(权限 {0})。"
  },
  {
   "en": "This run has no task '{0}'.",
   "es": "Esta ejecución no tiene la tarea '{0}'.",
   "ja": "この実行にタスク '{0}' はありません。",
   "ko": "이 실행에 태스크 '{0}' 이(가) 없습니다.",
   "re": "^이\\ 실행에\\ 태스크\\ '(.+?)'\\ 이\\(가\\)\\ 없습니다\\.$",
   "zh": "此次运行中没有任务 '{0}'。"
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
   "en": "This document is not in this knowledge base: {0}",
   "es": "Este documento no está en esta base de conocimiento: {0}",
   "ja": "このナレッジベースにないドキュメントです: {0}",
   "ko": "이 지식 베이스에 없는 문서입니다: {0}",
   "re": "^이\\ 지식\\ 베이스에\\ 없는\\ 문서입니다:\\ (.+?)$",
   "zh": "此文档不在该知识库中:{0}"
  },
  {
   "en": "This chunk is not in this knowledge base: {0}",
   "es": "Este fragmento no está en esta base de conocimiento: {0}",
   "ja": "このナレッジベースにないチャンクです: {0}",
   "ko": "이 지식 베이스에 없는 청크입니다: {0}",
   "re": "^이\\ 지식\\ 베이스에\\ 없는\\ 청크입니다:\\ (.+?)$",
   "zh": "此分块不在该知识库中:{0}"
  },
  {
   "en": "You do not have permission to register documents in this knowledge (HTTP {0}).",
   "es": "No tiene permiso para registrar documentos en este conocimiento (HTTP {0}).",
   "ja": "このナレッジにドキュメントを登録する権限がありません(HTTP {0})。",
   "ko": "이 지식에 문서를 등록할 권한이 없습니다(HTTP {0}).",
   "re": "^이\\ 지식에\\ 문서를\\ 등록할\\ 권한이\\ 없습니다\\(HTTP\\ (.+?)\\)\\.$",
   "zh": "您无权向此知识库注册文档(HTTP {0})。"
  },
  {
   "en": "A quota for resource type '{0}' is already registered in this cluster.",
   "es": "Ya hay una cuota registrada para el tipo de recurso '{0}' en este clúster.",
   "ja": "このクラスターにはリソースタイプ '{0}' のクォータがすでに登録されています。",
   "ko": "이 클러스터에는 리소스 타입 '{0}' 쿼터가 이미 등록되어 있습니다.",
   "re": "^이\\ 클러스터에는\\ 리소스\\ 타입\\ '(.+?)'\\ 쿼터가\\ 이미\\ 등록되어\\ 있습니다\\.$",
   "zh": "此集群中已注册资源类型 '{0}' 的配额。"
  },
  {
   "en": "This pack belongs to '{0}' — it cannot be deployed with the key of '{1}'.",
   "es": "Este paquete pertenece a '{0}': no se puede desplegar con la clave de '{1}'.",
   "ja": "このパックは '{0}' のものです — '{1}' のキーではデプロイできません。",
   "ko": "이 팩은 '{0}' 의 것입니다 — '{1}' 의 키로는 배포할 수 없습니다.",
   "re": "^이\\ 팩은\\ '(.+?)'\\ 의\\ 것입니다\\ —\\ '(.+?)'\\ 의\\ 키로는\\ 배포할\\ 수\\ 없습니다\\.$",
   "zh": "此包属于 '{0}' — 无法使用 '{1}' 的密钥部署。"
  },
  {
   "en": "This platform understands pack protocol {0} (pack: {1}).",
   "es": "Esta plataforma admite el protocolo de paquete {0} (paquete: {1}).",
   "ja": "このプラットフォームはパック protocol {0} に対応しています(パック: {1})。",
   "ko": "이 플랫폼은 팩 protocol {0} 을 압니다(팩: {1}).",
   "re": "^이\\ 플랫폼은\\ 팩\\ protocol\\ (.+?)\\ 을\\ 압니다\\(팩:\\ (.+?)\\)\\.$",
   "zh": "此平台支持包 protocol {0}(包:{1})。"
  },
  {
   "en": "{0} batch(es) are in progress in this environment — apply after they finish.",
   "es": "Hay {0} lotes en curso en este entorno: solicite después de que terminen.",
   "ja": "この環境で進行中のバッチが {0} 個あります — 完了後に申請してください。",
   "ko": "이 환경에서 진행 중인 배치가 {0}개입니다 — 끝난 뒤 신청하세요.",
   "re": "^이\\ 환경에서\\ 진행\\ 중인\\ 배치가\\ (.+?)개입니다\\ —\\ 끝난\\ 뒤\\ 신청하세요\\.$",
   "zh": "此环境中有 {0} 个批处理正在进行 — 请在其完成后再申请。"
  },
  {
   "en": "Cannot roll back because revision {0} is not in the history.",
   "es": "No se puede revertir porque la revisión {0} no está en el historial.",
   "ja": "履歴に revision {0} がないためロールバックできません。",
   "ko": "이력에 revision {0} 이(가) 없어 롤백할 수 없습니다.",
   "re": "^이력에\\ revision\\ (.+?)\\ 이\\(가\\)\\ 없어\\ 롤백할\\ 수\\ 없습니다\\.$",
   "zh": "历史记录中没有 revision {0},无法回滚。"
  },
  {
   "en": "Renamed '{0}' → '{1}'",
   "es": "Cambio de nombre '{0}' → '{1}'",
   "ja": "名前変更 '{0}' → '{1}'",
   "ko": "이름 변경 '{0}' → '{1}'",
   "re": "^이름\\ 변경\\ '(.+?)'\\ →\\ '(.+?)'$",
   "zh": "重命名 '{0}' → '{1}'"
  },
  {
   "en": "Rename failed: {0}",
   "es": "Error al cambiar el nombre: {0}",
   "ja": "名前の変更に失敗しました: {0}",
   "ko": "이름 변경 실패: {0}",
   "re": "^이름\\ 변경\\ 실패:\\ (.+?)$",
   "zh": "重命名失败:{0}"
  },
  {
   "en": "Multiple servings are named '{0}' — use the serving id.",
   "es": "Hay varios servicios llamados '{0}': use el id del servicio.",
   "ja": "名前が '{0}' のサービングが複数あります — サービング id を使用してください。",
   "ko": "이름이 '{0}' 인 서빙이 여럿입니다 — 서빙 id 를 쓰세요.",
   "re": "^이름이\\ '(.+?)'\\ 인\\ 서빙이\\ 여럿입니다\\ —\\ 서빙\\ id\\ 를\\ 쓰세요\\.$",
   "zh": "有多个名为 '{0}' 的服务 — 请使用服务 id。"
  },
  {
   "en": "The email '{0}' is already in use.",
   "es": "El correo electrónico '{0}' ya está en uso.",
   "ja": "メールアドレス '{0}' はすでに使用されています。",
   "ko": "이메일 '{0}' 은(는) 이미 사용 중입니다.",
   "re": "^이메일\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 사용\\ 중입니다\\.$",
   "zh": "邮箱 '{0}' 已被使用。"
  },
  {
   "en": "No user was found with the email '{0}'.",
   "es": "No se encontró ningún usuario con el correo electrónico '{0}'.",
   "ja": "メールアドレス '{0}' のユーザーが見つかりません。",
   "ko": "이메일 '{0}' 의 사용자를 찾을 수 없습니다.",
   "re": "^이메일\\ '(.+?)'\\ 의\\ 사용자를\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到邮箱为 '{0}' 的用户。"
  },
  {
   "en": "Not a valid email format: {0}",
   "es": "No tiene formato de correo electrónico: {0}",
   "ja": "メールアドレスの形式ではありません: {0}",
   "ko": "이메일 형식이 아닙니다: {0}",
   "re": "^이메일\\ 형식이\\ 아닙니다:\\ (.+?)$",
   "zh": "不是有效的邮箱格式:{0}"
  },
  {
   "en": "Already in {0} state.",
   "es": "Ya está en estado {0}.",
   "ja": "すでに {0} 状態です。",
   "ko": "이미 {0} 상태입니다.",
   "re": "^이미\\ (.+?)\\ 상태입니다\\.$",
   "zh": "已处于 {0} 状态。"
  },
  {
   "en": "The session has already ended ({0}).",
   "es": "La sesión ya ha finalizado ({0}).",
   "ja": "すでに終了したセッションです({0})。",
   "ko": "이미 끝난 세션입니다({0}).",
   "re": "^이미\\ 끝난\\ 세션입니다\\((.+?)\\)\\.$",
   "zh": "该会话已结束({0})。"
  },
  {
   "en": "The run has already ended ({0}).",
   "es": "La ejecución ya ha finalizado ({0}).",
   "ja": "すでに終了した実行です({0})。",
   "ko": "이미 끝난 실행입니다({0}).",
   "re": "^이미\\ 끝난\\ 실행입니다\\((.+?)\\)\\.$",
   "zh": "该运行已结束({0})。"
  },
  {
   "en": "This email is already registered: {0}",
   "es": "Este correo electrónico ya está registrado: {0}",
   "ja": "すでに登録されているメールアドレスです: {0}",
   "ko": "이미 등록된 이메일입니다: {0}",
   "re": "^이미\\ 등록된\\ 이메일입니다:\\ (.+?)$",
   "zh": "该邮箱已注册:{0}"
  },
  {
   "en": "Some users are already members: {0}",
   "es": "Algunos usuarios ya son miembros: {0}",
   "ja": "すでにメンバーのユーザーがいます: {0}",
   "ko": "이미 멤버인 사용자가 있습니다: {0}",
   "re": "^이미\\ 멤버인\\ 사용자가\\ 있습니다:\\ (.+?)$",
   "zh": "部分用户已是成员:{0}"
  },
  {
   "en": "Already running (v{0}).",
   "es": "Ya está en ejecución (v{0}).",
   "ja": "すでに実行中です(v{0})。",
   "ko": "이미 실행 중입니다(v{0}).",
   "re": "^이미\\ 실행\\ 중입니다\\(v(.+?)\\)\\.$",
   "zh": "已在运行(v{0})。"
  },
  {
   "en": "The training job '{0}' has already ended and cannot be canceled.",
   "es": "El trabajo de entrenamiento '{0}' ya ha finalizado y no se puede cancelar.",
   "ja": "すでに終了した学習ジョブ('{0}')はキャンセルできません。",
   "ko": "이미 종료된 학습 잡('{0}')은 취소할 수 없습니다.",
   "re": "^이미\\ 종료된\\ 학습\\ 잡\\('(.+?)'\\)은\\ 취소할\\ 수\\ 없습니다\\.$",
   "zh": "已结束的训练作业('{0}')无法取消。"
  },
  {
   "en": "This request has already been processed (status={0}).",
   "es": "Esta solicitud ya fue procesada (status={0}).",
   "ja": "すでに処理済みの申請です(status={0})。",
   "ko": "이미 처리된 신청입니다(status={0}).",
   "re": "^이미\\ 처리된\\ 신청입니다\\(status=(.+?)\\)\\.$",
   "zh": "该申请已处理(status={0})。"
  },
  {
   "en": "Image '{0}' cannot be deleted because resources reference it.",
   "es": "No se puede eliminar la imagen '{0}' porque hay recursos que la referencian.",
   "ja": "イメージ '{0}' を参照するリソースがあるため削除できません。",
   "ko": "이미지 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^이미지\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用镜像 '{0}' 的资源,无法删除。"
  },
  {
   "en": "Image '{0}' was not found.",
   "es": "No se encontró la imagen '{0}'.",
   "ja": "イメージ '{0}' が見つかりません。",
   "ko": "이미지 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^이미지\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到镜像 '{0}'。"
  },
  {
   "en": "Image '{0}' does not exist.",
   "es": "La imagen '{0}' no existe.",
   "ja": "イメージ '{0}' は存在しません。",
   "ko": "이미지 '{0}' 이(가) 존재하지 않습니다.",
   "re": "^이미지\\ '(.+?)'\\ 이\\(가\\)\\ 존재하지\\ 않습니다\\.$",
   "zh": "镜像 '{0}' 不存在。"
  },
  {
   "en": "Image {0} has no harborUrl.",
   "es": "La imagen {0} no tiene harborUrl.",
   "ja": "イメージ {0} に harborUrl がありません。",
   "ko": "이미지 {0} 에 harborUrl 이 없습니다.",
   "re": "^이미지\\ (.+?)\\ 에\\ harborUrl\\ 이\\ 없습니다\\.$",
   "zh": "镜像 {0} 没有 harborUrl。"
  },
  {
   "en": "There is no scan result for image {0} ({1}) — try again after the scan finishes.",
   "es": "No hay resultado de análisis para la imagen {0} ({1}): vuelva a intentarlo cuando termine el análisis.",
   "ja": "イメージ {0} のスキャン結果がありません({1}) — スキャン完了後にもう一度お試しください。",
   "ko": "이미지 {0} 의 스캔 결과가 없습니다({1}) — 스캔이 끝난 뒤 다시 시도하세요.",
   "re": "^이미지\\ (.+?)\\ 의\\ 스캔\\ 결과가\\ 없습니다\\((.+?)\\)\\ —\\ 스캔이\\ 끝난\\ 뒤\\ 다시\\ 시도하세요\\.$",
   "zh": "镜像 {0} 没有扫描结果({1})— 请在扫描完成后重试。"
  },
  {
   "en": "The image name '{0}' already exists.",
   "es": "El nombre de imagen '{0}' ya existe.",
   "ja": "イメージ名 '{0}' はすでに存在します。",
   "ko": "이미지 이름 '{0}' 은(는) 이미 존재합니다.",
   "re": "^이미지\\ 이름\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "镜像名称 '{0}' 已存在。"
  },
  {
   "en": "Inline env: {0} ({1})",
   "es": "Variables env en línea: {0} ({1})",
   "ja": "インライン env {0} 件({1})",
   "ko": "인라인 env {0}개({1})",
   "re": "^인라인\\ env\\ (.+?)개\\((.+?)\\)$",
   "zh": "内联 env {0} 个({1})"
  },
  {
   "en": "Argument rule #{0} has no argument name (arg).",
   "es": "La regla de argumentos n.º {0} no tiene nombre de argumento (arg).",
   "ja": "引数ルール {0} 番に引数名(arg)がありません。",
   "ko": "인자 규칙 {0}번에 인자 이름(arg)이 없습니다.",
   "re": "^인자\\ 규칙\\ (.+?)번에\\ 인자\\ 이름\\(arg\\)이\\ 없습니다\\.$",
   "zh": "参数规则第 {0} 条缺少参数名称(arg)。"
  },
  {
   "en": "The op of argument rule #{0} must be one of {1}.",
   "es": "El op de la regla de argumentos n.º {0} debe ser uno de {1}.",
   "ja": "引数ルール {0} 番の op は {1} のいずれかです。",
   "ko": "인자 규칙 {0}번의 op 는 {1} 중 하나입니다.",
   "re": "^인자\\ 규칙\\ (.+?)번의\\ op\\ 는\\ (.+?)\\ 중\\ 하나입니다\\.$",
   "zh": "参数规则第 {0} 条的 op 必须是 {1} 之一。"
  },
  {
   "en": "The value of argument rule #{0} must be a number.",
   "es": "El valor de la regla de argumentos n.º {0} debe ser un número.",
   "ja": "引数ルール {0} 番の値は数値である必要があります。",
   "ko": "인자 규칙 {0}번의 값은 숫자여야 합니다.",
   "re": "^인자\\ 규칙\\ (.+?)번의\\ 값은\\ 숫자여야\\ 합니다\\.$",
   "zh": "参数规则第 {0} 条的值必须是数字。"
  },
  {
   "en": "The regular expression of argument rule #{0} is invalid: {1}",
   "es": "La expresión regular de la regla de argumentos n.º {0} no es válida: {1}",
   "ja": "引数ルール {0} 番の正規表現が正しくありません: {1}",
   "ko": "인자 규칙 {0}번의 정규식이 올바르지 않습니다: {1}",
   "re": "^인자\\ 규칙\\ (.+?)번의\\ 정규식이\\ 올바르지\\ 않습니다:\\ (.+?)$",
   "zh": "参数规则第 {0} 条的正则表达式无效:{1}"
  },
  {
   "en": "Argument rule #{0} is not an object.",
   "es": "La regla de argumentos n.º {0} no es un objeto.",
   "ja": "引数ルール {0} 番がオブジェクトではありません。",
   "ko": "인자 규칙 {0}번이 객체가 아닙니다.",
   "re": "^인자\\ 규칙\\ (.+?)번이\\ 객체가\\ 아닙니다\\.$",
   "zh": "参数规则第 {0} 条不是对象。"
  },
  {
   "en": "Failed to configure the authentication step ({0}): {1}",
   "es": "Error al configurar el paso de autenticación ({0}): {1}",
   "ja": "認証ステップの設定に失敗しました({0}): {1}",
   "ko": "인증 단계 설정 실패({0}): {1}",
   "re": "^인증\\ 단계\\ 설정\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "设置认证步骤失败({0}):{1}"
  },
  {
   "en": "Failed to look up authentication steps ({0})",
   "es": "Error al consultar los pasos de autenticación ({0})",
   "ja": "認証ステップの取得に失敗しました({0})",
   "ko": "인증 단계 조회 실패({0})",
   "re": "^인증\\ 단계\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询认证步骤失败({0})"
  },
  {
   "en": "Failed to add the authentication step ({0}, {1}): {2}",
   "es": "Error al añadir el paso de autenticación ({0}, {1}): {2}",
   "ja": "認証ステップの追加に失敗しました({0}, {1}): {2}",
   "ko": "인증 단계 추가 실패({0}, {1}): {2}",
   "re": "^인증\\ 단계\\ 추가\\ 실패\\((.+?),\\ (.+?)\\):\\ (.+?)$",
   "zh": "添加认证步骤失败({0}, {1}):{2}"
  },
  {
   "en": "Authentication server call failed: {0}",
   "es": "Error al llamar al servidor de autenticación: {0}",
   "ja": "認証サーバーの呼び出しに失敗しました: {0}",
   "ko": "인증 서버 호출 실패: {0}",
   "re": "^인증\\ 서버\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "调用认证服务器失败:{0}"
  },
  {
   "en": "Failed to create the authentication flow ({0}): {1}",
   "es": "Error al crear el flujo de autenticación ({0}): {1}",
   "ja": "認証フローの作成に失敗しました({0}): {1}",
   "ko": "인증 플로우 생성 실패({0}): {1}",
   "re": "^인증\\ 플로우\\ 생성\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "创建认证流程失败({0}):{1}"
  },
  {
   "en": "Failed to look up the authentication flow ({0})",
   "es": "Error al consultar el flujo de autenticación ({0})",
   "ja": "認証フローの取得に失敗しました({0})",
   "ko": "인증 플로우 조회 실패({0})",
   "re": "^인증\\ 플로우\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询认证流程失败({0})"
  },
  {
   "en": "Read failed: {0}",
   "es": "Error de lectura: {0}",
   "ja": "読み取りに失敗しました: {0}",
   "ko": "읽기 실패: {0}",
   "re": "^읽기\\ 실패:\\ (.+?)$",
   "zh": "读取失败:{0}"
  },
  {
   "en": "Failed to update the credentials Secret ({0})",
   "es": "Error al actualizar el Secret de credenciales ({0})",
   "ja": "認証情報 Secret の更新に失敗しました({0})",
   "ko": "자격 증명 Secret 갱신 실패({0})",
   "re": "^자격\\ 증명\\ Secret\\ 갱신\\ 실패\\((.+?)\\)$",
   "zh": "更新凭据 Secret 失败({0})"
  },
  {
   "en": "Failed to create the credentials Secret ({0})",
   "es": "Error al crear el Secret de credenciales ({0})",
   "ja": "認証情報 Secret の作成に失敗しました({0})",
   "ko": "자격 증명 Secret 생성 실패({0})",
   "re": "^자격\\ 증명\\ Secret\\ 생성\\ 실패\\((.+?)\\)$",
   "zh": "创建凭据 Secret 失败({0})"
  },
  {
   "en": "Failed to look up the credentials Secret ({0})",
   "es": "Error al consultar el Secret de credenciales ({0})",
   "ja": "認証情報 Secret の取得に失敗しました({0})",
   "ko": "자격 증명 Secret 조회 실패({0})",
   "re": "^자격\\ 증명\\ Secret\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询凭据 Secret 失败({0})"
  },
  {
   "en": "Failed to configure autoscaling (HPA): {0}",
   "es": "No se pudo configurar el autoescalado (HPA): {0}",
   "ja": "自動スケーリング(HPA)を設定できませんでした: {0}",
   "ko": "자동 확장(HPA)을 설정하지 못했습니다: {0}",
   "re": "^자동\\ 확장\\(HPA\\)을\\ 설정하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法设置自动扩缩容(HPA):{0}"
  },
  {
   "en": "Child chunk '{0}' was not found.",
   "es": "No se encontró el fragmento hijo '{0}'.",
   "ja": "子チャンク '{0}' が見つかりません。",
   "ko": "자식 청크 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^자식\\ 청크\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到子分块 '{0}'。"
  },
  {
   "en": "Resource configuration '{0}' was not found.",
   "es": "No se encontró la configuración de recursos '{0}'.",
   "ja": "リソース設定 '{0}' が見つかりません。",
   "ko": "자원 설정 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^자원\\ 설정\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到资源配置 '{0}'。"
  },
  {
   "en": "Image saved from workspace '{0}'",
   "es": "Imagen guardada desde el espacio de trabajo '{0}'",
   "ja": "作業スペース '{0}' で保存したイメージ",
   "ko": "작업 공간 '{0}' 에서 저장한 이미지",
   "re": "^작업\\ 공간\\ '(.+?)'\\ 에서\\ 저장한\\ 이미지$",
   "zh": "从工作区 '{0}' 保存的镜像"
  },
  {
   "en": "The path is outside the workspace: {0}",
   "es": "La ruta está fuera del espacio de trabajo: {0}",
   "ja": "作業スペース外のパスです: {0}",
   "ko": "작업 공간 밖의 경로입니다: {0}",
   "re": "^작업\\ 공간\\ 밖의\\ 경로입니다:\\ (.+?)$",
   "zh": "该路径在工作区之外:{0}"
  },
  {
   "en": "Failed to check the workspace status: {0}",
   "es": "No se pudo comprobar el estado del espacio de trabajo: {0}",
   "ja": "作業スペースの状態を確認できませんでした: {0}",
   "ko": "작업 공간 상태를 확인하지 못했습니다: {0}",
   "re": "^작업\\ 공간\\ 상태를\\ 확인하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法确认工作区状态:{0}"
  },
  {
   "en": "Failed to determine the workspace access address: {0}",
   "es": "No se pudo determinar la dirección de acceso del espacio de trabajo: {0}",
   "ja": "作業スペースの接続アドレスを決定できませんでした: {0}",
   "ko": "작업 공간 접속 주소를 정하지 못했습니다: {0}",
   "re": "^작업\\ 공간\\ 접속\\ 주소를\\ 정하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法确定工作区的访问地址:{0}"
  },
  {
   "en": "Failed to run the workspace: {0}",
   "es": "No se pudo ejecutar el espacio de trabajo: {0}",
   "ja": "作業スペースを実行できませんでした: {0}",
   "ko": "작업 공간을 실행하지 못했습니다: {0}",
   "re": "^작업\\ 공간을\\ 실행하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法运行工作区:{0}"
  },
  {
   "en": "Failed to read the workspace's installation list: {0}",
   "es": "No se pudo leer la lista de instalación del espacio de trabajo: {0}",
   "ja": "作業スペースのインストール一覧を読み取れませんでした: {0}",
   "ko": "작업 공간의 설치 목록을 읽지 못했습니다: {0}",
   "re": "^작업\\ 공간의\\ 설치\\ 목록을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取工作区的安装列表:{0}"
  },
  {
   "en": "Volumes not in the workspace namespace ({0}) cannot be attached: {1} — attach only volumes created in the same namespace.",
   "es": "No se pueden vincular volúmenes que no están en el espacio de nombres del espacio de trabajo ({0}): {1}. Vincule solo volúmenes creados en el mismo espacio de nombres.",
   "ja": "作業スペースのネームスペース({0})にないボリュームは接続できません: {1} — 同じネームスペースで作成したボリュームのみ接続してください。",
   "ko": "작업공간 네임스페이스({0})에 없는 볼륨은 연결할 수 없습니다: {1} — 같은 네임스페이스에 만든 볼륨만 연결하세요.",
   "re": "^작업공간\\ 네임스페이스\\((.+?)\\)에\\ 없는\\ 볼륨은\\ 연결할\\ 수\\ 없습니다:\\ (.+?)\\ —\\ 같은\\ 네임스페이스에\\ 만든\\ 볼륨만\\ 연결하세요\\.$",
   "zh": "无法连接不在工作区命名空间({0})中的卷:{1} — 请只连接在同一命名空间中创建的卷。"
  },
  {
   "en": "There is no job execution configuration ({0}) — specify the standard script/image/catalog id in the model-service ConfigMap.",
   "es": "No hay configuración de ejecución del trabajo ({0}): especifique el script estándar, la imagen y el id de catálogo en el ConfigMap de model-service.",
   "ja": "ジョブ実行設定がありません({0}) — model-service ConfigMap に標準スクリプト/イメージ/カタログ id を指定してください。",
   "ko": "잡 실행 설정이 없습니다({0}) — model-service ConfigMap 에 표준 스크립트/이미지/카탈로그 id 를 지정하세요.",
   "re": "^잡\\ 실행\\ 설정이\\ 없습니다\\((.+?)\\)\\ —\\ model\\-service\\ ConfigMap\\ 에\\ 표준\\ 스크립트/이미지/카탈로그\\ id\\ 를\\ 지정하세요\\.$",
   "zh": "没有作业执行配置({0})— 请在 model-service ConfigMap 中指定标准脚本/镜像/目录 id。"
  },
  {
   "en": "Failed to cancel the job: {0}",
   "es": "Error al cancelar el trabajo: {0}",
   "ja": "ジョブのキャンセルに失敗しました: {0}",
   "ko": "잡 취소 실패: {0}",
   "re": "^잡\\ 취소\\ 실패:\\ (.+?)$",
   "zh": "取消作业失败:{0}"
  },
  {
   "en": "Repository GET failed ({0})",
   "es": "Error en GET del repositorio ({0})",
   "ja": "リポジトリの GET に失敗しました({0})",
   "ko": "저장소 GET 실패({0})",
   "re": "^저장소\\ GET\\ 실패\\((.+?)\\)$",
   "zh": "仓库 GET 失败({0})"
  },
  {
   "en": "Repository PUT failed ({0}): {1}",
   "es": "Error en PUT del repositorio ({0}): {1}",
   "ja": "リポジトリの PUT に失敗しました({0}): {1}",
   "ko": "저장소 PUT 실패({0}): {1}",
   "re": "^저장소\\ PUT\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "仓库 PUT 失败({0}):{1}"
  },
  {
   "en": "Repository {0} failed ({1}): {2}",
   "es": "Error en {0} del repositorio ({1}): {2}",
   "ja": "リポジトリの {0} に失敗しました({1}): {2}",
   "ko": "저장소 {0} 실패({1}): {2}",
   "re": "^저장소\\ (.+?)\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "仓库 {0} 失败({1}):{2}"
  },
  {
   "en": "Failed to write to the repository: {0}",
   "es": "Error al escribir en el repositorio: {0}",
   "ja": "リポジトリへの書き込みに失敗しました: {0}",
   "ko": "저장소 쓰기에 실패했습니다: {0}",
   "re": "^저장소\\ 쓰기에\\ 실패했습니다:\\ (.+?)$",
   "zh": "写入仓库失败:{0}"
  },
  {
   "en": "Failed to download the repository archive: {0}",
   "es": "No se pudo descargar el archivo del repositorio: {0}",
   "ja": "リポジトリのアーカイブを取得できませんでした: {0}",
   "ko": "저장소 아카이브를 받지 못했습니다: {0}",
   "re": "^저장소\\ 아카이브를\\ 받지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取仓库归档:{0}"
  },
  {
   "en": "Repository connection failed: {0}",
   "es": "Error de conexión con el repositorio: {0}",
   "ja": "リポジトリへの接続に失敗しました: {0}",
   "ko": "저장소 연결 실패: {0}",
   "re": "^저장소\\ 연결\\ 실패:\\ (.+?)$",
   "zh": "连接仓库失败:{0}"
  },
  {
   "en": "The repository request failed: {0}",
   "es": "Error en la solicitud al repositorio: {0}",
   "ja": "リポジトリへのリクエストが失敗しました: {0}",
   "ko": "저장소 요청이 실패했습니다: {0}",
   "re": "^저장소\\ 요청이\\ 실패했습니다:\\ (.+?)$",
   "zh": "仓库请求失败:{0}"
  },
  {
   "en": "Repository access was denied (HTTP {0}) — check the token.",
   "es": "Se denegó el acceso al repositorio (HTTP {0}): compruebe el token.",
   "ja": "リポジトリへのアクセスが拒否されました(HTTP {0}) — トークンを確認してください。",
   "ko": "저장소 접근이 거부되었습니다(HTTP {0}) — 토큰을 확인하세요.",
   "re": "^저장소\\ 접근이\\ 거부되었습니다\\(HTTP\\ (.+?)\\)\\ —\\ 토큰을\\ 확인하세요\\.$",
   "zh": "仓库访问被拒绝(HTTP {0})— 请检查令牌。"
  },
  {
   "en": "Repository connection failed: {0}",
   "es": "Error de conexión con el repositorio: {0}",
   "ja": "リポジトリへの接続に失敗しました: {0}",
   "ko": "저장소 접속 실패: {0}",
   "re": "^저장소\\ 접속\\ 실패:\\ (.+?)$",
   "zh": "连接仓库失败:{0}"
  },
  {
   "en": "Repository commit {0}",
   "es": "Commit del repositorio {0}",
   "ja": "リポジトリコミット {0}",
   "ko": "저장소 커밋 {0}",
   "re": "^저장소\\ 커밋\\ (.+?)$",
   "zh": "仓库提交 {0}"
  },
  {
   "en": "The repository exceeds the download limit ({1}) at {0}.",
   "es": "El repositorio supera el límite de descarga ({1}) con {0}.",
   "ja": "リポジトリが {0} でダウンロード上限({1})を超えています。",
   "ko": "저장소가 {0} 로 내려받기 상한({1})을 넘습니다.",
   "re": "^저장소가\\ (.+?)\\ 로\\ 내려받기\\ 상한\\((.+?)\\)을\\ 넘습니다\\.$",
   "zh": "仓库在 {0} 时超过下载上限({1})。"
  },
  {
   "en": "The repository rejected the write: {0}",
   "es": "El repositorio rechazó la escritura: {0}",
   "ja": "リポジトリが書き込みを拒否しました: {0}",
   "ko": "저장소가 쓰기를 거절했습니다: {0}",
   "re": "^저장소가\\ 쓰기를\\ 거절했습니다:\\ (.+?)$",
   "zh": "仓库拒绝了写入:{0}"
  },
  {
   "en": "Failed to read the repository: {0}",
   "es": "No se pudo leer el repositorio: {0}",
   "ja": "リポジトリを読み取れませんでした: {0}",
   "ko": "저장소를 읽지 못했습니다: {0}",
   "re": "^저장소를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取仓库:{0}"
  },
  {
   "en": "Failed to look up the repository: {0}",
   "es": "No se pudo consultar el repositorio: {0}",
   "ja": "リポジトリを取得できませんでした: {0}",
   "ko": "저장소를 조회하지 못했습니다: {0}",
   "re": "^저장소를\\ 조회하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法查询仓库:{0}"
  },
  {
   "en": "Failed to apply the CI workflow to the repository: {0}",
   "es": "No se pudo aplicar el flujo de trabajo de CI al repositorio: {0}",
   "ja": "リポジトリに CI ワークフローを反映できませんでした: {0}",
   "ko": "저장소에 CI 워크플로를 반영하지 못했습니다: {0}",
   "re": "^저장소에\\ CI\\ 워크플로를\\ 반영하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法将 CI 工作流应用到仓库:{0}"
  },
  {
   "en": "Applied definition edited in the repository ({0})",
   "es": "Definición editada en el repositorio aplicada ({0})",
   "ja": "リポジトリで修正した定義を反映({0})",
   "ko": "저장소에서 고친 정의 반영({0})",
   "re": "^저장소에서\\ 고친\\ 정의\\ 반영\\((.+?)\\)$",
   "zh": "应用在仓库中修改的定义({0})"
  },
  {
   "en": "Failed to read the artifact from the repository: {0}",
   "es": "No se pudo leer el artefacto del repositorio: {0}",
   "ja": "リポジトリから成果物を読み取れませんでした: {0}",
   "ko": "저장소에서 산출물을 읽지 못했습니다: {0}",
   "re": "^저장소에서\\ 산출물을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法从仓库读取产物:{0}"
  },
  {
   "en": "The access address '{0}' is used by another deployment.",
   "es": "La dirección de acceso '{0}' está en uso por otro despliegue.",
   "ja": "接続アドレス '{0}' は別のデプロイで使用されています。",
   "ko": "접속 주소 '{0}' 은(는) 다른 배포가 쓰고 있습니다.",
   "re": "^접속\\ 주소\\ '(.+?)'\\ 은\\(는\\)\\ 다른\\ 배포가\\ 쓰고\\ 있습니다\\.$",
   "zh": "访问地址 '{0}' 正被其他部署使用。"
  },
  {
   "en": "The access address '{0}' is already used by another service's gateway route ({1}) — choose a different subdomain or access method.",
   "es": "La dirección de acceso '{0}' ya la usa la ruta de gateway de otro servicio ({1}): elija otro subdominio u otro método de acceso.",
   "ja": "接続アドレス '{0}' はすでに別のサービスのゲートウェイルート({1})で使用されています — 別のサブドメインまたは接続方式を選んでください。",
   "ko": "접속 주소 '{0}' 은(는) 이미 다른 서비스의 게이트웨이 라우트({1})가 쓰고 있습니다 — 다른 서브도메인이나 접속 방식을 고르세요.",
   "re": "^접속\\ 주소\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 다른\\ 서비스의\\ 게이트웨이\\ 라우트\\((.+?)\\)가\\ 쓰고\\ 있습니다\\ —\\ 다른\\ 서브도메인이나\\ 접속\\ 방식을\\ 고르세요\\.$",
   "zh": "访问地址 '{0}' 已被其他服务的网关路由({1})使用 — 请选择其他子域名或访问方式。"
  },
  {
   "en": "The access address '{0}' is already used by another service's gateway route ({1}) — choose a different name or access method.",
   "es": "La dirección de acceso '{0}' ya la usa la ruta de gateway de otro servicio ({1}): elija otro nombre u otro método de acceso.",
   "ja": "接続アドレス '{0}' はすでに別のサービスのゲートウェイルート({1})で使用されています — 別の名前または接続方式を選んでください。",
   "ko": "접속 주소 '{0}' 은(는) 이미 다른 서비스의 게이트웨이 라우트({1})가 쓰고 있습니다 — 다른 이름이나 접속 방식을 고르세요.",
   "re": "^접속\\ 주소\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 다른\\ 서비스의\\ 게이트웨이\\ 라우트\\((.+?)\\)가\\ 쓰고\\ 있습니다\\ —\\ 다른\\ 이름이나\\ 접속\\ 방식을\\ 고르세요\\.$",
   "zh": "访问地址 '{0}' 已被其他服务的网关路由({1})使用 — 请选择其他名称或访问方式。"
  },
  {
   "en": "The regular expression is invalid: {0}",
   "es": "La expresión regular no es válida: {0}",
   "ja": "正規表現が正しくありません: {0}",
   "ko": "정규식이 올바르지 않습니다: {0}",
   "re": "^정규식이\\ 올바르지\\ 않습니다:\\ (.+?)$",
   "zh": "正则表达式无效:{0}"
  },
  {
   "en": "Assembly delegation failed ({0}): {1}",
   "es": "Error en la delegación del ensamblado ({0}): {1}",
   "ja": "アセンブリの委任に失敗しました({0}): {1}",
   "ko": "조립 위임 실패({0}): {1}",
   "re": "^조립\\ 위임\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "组装委托失败({0}):{1}"
  },
  {
   "en": "Assembly delegation call failed: {0}",
   "es": "Error al llamar a la delegación del ensamblado: {0}",
   "ja": "アセンブリ委任の呼び出しに失敗しました: {0}",
   "ko": "조립 위임 호출 실패: {0}",
   "re": "^조립\\ 위임\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "调用组装委托失败:{0}"
  },
  {
   "en": "Nonexistent permission key: {0}",
   "es": "Clave de permiso inexistente: {0}",
   "ja": "存在しない権限キー: {0}",
   "ko": "존재하지 않는 권한 키: {0}",
   "re": "^존재하지\\ 않는\\ 권한\\ 키:\\ (.+?)$",
   "zh": "不存在的权限键:{0}"
  },
  {
   "en": "The address must start with http(s)://: {0}",
   "es": "La dirección debe comenzar con http(s)://: {0}",
   "ja": "アドレスは http(s):// で始まる必要があります: {0}",
   "ko": "주소는 http(s):// 로 시작해야 합니다: {0}",
   "re": "^주소는\\ http\\(s\\)://\\ 로\\ 시작해야\\ 합니다:\\ (.+?)$",
   "zh": "地址必须以 http(s):// 开头:{0}"
  },
  {
   "en": "Favorite '{0}' was not found.",
   "es": "No se encontró el favorito '{0}'.",
   "ja": "お気に入り '{0}' が見つかりません。",
   "ko": "즐겨찾기 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^즐겨찾기\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到收藏 '{0}'。"
  },
  {
   "en": "The index of knowledge '{0}' was built with '{1}', but the current model is '{2}'. Re-index with `flask reindex-vectors`.",
   "es": "El índice del conocimiento '{0}' se creó con '{1}', pero el modelo actual es '{2}'. Reindexe con `flask reindex-vectors`.",
   "ja": "ナレッジ '{0}' のインデックスは '{1}' で作成されましたが、現在のモデルは '{2}' です。`flask reindex-vectors` で再インデックスしてください。",
   "ko": "지식 '{0}' 색인은 '{1}' 로 만들어졌고 현재 모델은 '{2}' 입니다. `flask reindex-vectors` 로 재색인하세요.",
   "re": "^지식\\ '(.+?)'\\ 색인은\\ '(.+?)'\\ 로\\ 만들어졌고\\ 현재\\ 모델은\\ '(.+?)'\\ 입니다\\.\\ `flask\\ reindex\\-vectors`\\ 로\\ 재색인하세요\\.$",
   "zh": "知识库 '{0}' 的索引使用 '{1}' 创建,而当前模型为 '{2}'。请使用 `flask reindex-vectors` 重新建立索引。"
  },
  {
   "en": "Knowledge document '{0}' was not found.",
   "es": "No se encontró el documento de conocimiento '{0}'.",
   "ja": "ナレッジドキュメント '{0}' が見つかりません。",
   "ko": "지식 문서 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^지식\\ 문서\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到知识文档 '{0}'。"
  },
  {
   "en": "Knowledge base '{0}' was not found.",
   "es": "No se encontró la base de conocimiento '{0}'.",
   "ja": "ナレッジベース '{0}' が見つかりません。",
   "ko": "지식 베이스 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^지식\\ 베이스\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到知识库 '{0}'。"
  },
  {
   "en": "Cannot connect to the knowledge service: {0}",
   "es": "No se puede conectar con el servicio de conocimiento: {0}",
   "ja": "ナレッジサービスに接続できません: {0}",
   "ko": "지식 서비스에 연결할 수 없습니다: {0}",
   "re": "^지식\\ 서비스에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到知识服务:{0}"
  },
  {
   "en": "Knowledge source '{0}' was not found.",
   "es": "No se encontró la fuente de conocimiento '{0}'.",
   "ja": "ナレッジソース '{0}' が見つかりません。",
   "ko": "지식 소스 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^지식\\ 소스\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到知识源 '{0}'。"
  },
  {
   "en": "Unsupported kind: {0}",
   "es": "kind no admitido: {0}",
   "ja": "サポートされていない kind です: {0}",
   "ko": "지원하지 않는 kind 입니다: {0}",
   "re": "^지원하지\\ 않는\\ kind\\ 입니다:\\ (.+?)$",
   "zh": "不支持的 kind:{0}"
  },
  {
   "en": "Unsupported kind: {0} (supported: {1})",
   "es": "kind no admitido: {0} (admitidos: {1})",
   "ja": "サポートされていない kind です: {0}(利用可能: {1})",
   "ko": "지원하지 않는 kind 입니다: {0} (가능: {1})",
   "re": "^지원하지\\ 않는\\ kind\\ 입니다:\\ (.+?)\\ \\(가능:\\ (.+?)\\)$",
   "zh": "不支持的 kind:{0}(支持:{1})"
  },
  {
   "en": "Unsupported provider: {0}",
   "es": "provider no admitido: {0}",
   "ja": "サポートされていない provider です: {0}",
   "ko": "지원하지 않는 provider 입니다: {0}",
   "re": "^지원하지\\ 않는\\ provider\\ 입니다:\\ (.+?)$",
   "zh": "不支持的 provider:{0}"
  },
  {
   "en": "Unsupported role: {0}",
   "es": "role no admitido: {0}",
   "ja": "サポートされていない role: {0}",
   "ko": "지원하지 않는 role: {0}",
   "re": "^지원하지\\ 않는\\ role:\\ (.+?)$",
   "zh": "不支持的 role:{0}"
  },
  {
   "en": "Unsupported source type: {0}",
   "es": "Tipo de fuente no admitido: {0}",
   "ja": "サポートされていないソース種別です: {0}",
   "ko": "지원하지 않는 소스 종류입니다: {0}",
   "re": "^지원하지\\ 않는\\ 소스\\ 종류입니다:\\ (.+?)$",
   "zh": "不支持的源类型:{0}"
  },
  {
   "en": "Unsupported token version: {0}",
   "es": "Versión de token no compatible: {0}",
   "ja": "サポートされていないトークンバージョン: {0}",
   "ko": "지원하지 않는 토큰 버전: {0}",
   "re": "^지원하지\\ 않는\\ 토큰\\ 버전:\\ (.+?)$",
   "zh": "不支持的令牌版本:{0}"
  },
  {
   "en": "Unsupported format: {0}",
   "es": "Formato no admitido: {0}",
   "ja": "サポートされていない形式です: {0}",
   "ko": "지원하지 않는 형식입니다: {0}",
   "re": "^지원하지\\ 않는\\ 형식입니다:\\ (.+?)$",
   "zh": "不支持的格式:{0}"
  },
  {
   "en": "Instruction version '{0}' was not found.",
   "es": "No se encontró la versión de instrucciones '{0}'.",
   "ja": "指示バージョン '{0}' が見つかりません。",
   "ko": "지침 버전 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^지침\\ 버전\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到指令版本 '{0}'。"
  },
  {
   "en": "Failed to retrieve metrics: {0}",
   "es": "No se pudieron obtener las métricas: {0}",
   "ja": "指標を取得できませんでした: {0}",
   "ko": "지표를 가져오지 못했습니다: {0}",
   "re": "^지표를\\ 가져오지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取指标:{0}"
  },
  {
   "en": "The content is identical to the previous version v{0} (no changes). To create it anyway, use force=true.",
   "es": "El contenido es idéntico al de la versión anterior v{0} (sin cambios). Para crearla de todos modos, use force=true.",
   "ja": "直前のバージョン v{0} と内容が同じです(変更なし)。強制的に作成するには force=true を指定してください。",
   "ko": "직전 버전 v{0} 과 내용이 같습니다(변경 없음). 강제로 만들려면 force=true.",
   "re": "^직전\\ 버전\\ v(.+?)\\ 과\\ 내용이\\ 같습니다\\(변경\\ 없음\\)\\.\\ 강제로\\ 만들려면\\ force=true\\.$",
   "zh": "内容与上一版本 v{0} 相同(无变更)。如需强制创建,请使用 force=true。"
  },
  {
   "en": "There is no entry function: {0}",
   "es": "No hay función de entrada: {0}",
   "ja": "エントリ関数がありません: {0}",
   "ko": "진입 함수가 없습니다: {0}",
   "re": "^진입\\ 함수가\\ 없습니다:\\ (.+?)$",
   "zh": "没有入口函数:{0}"
  },
  {
   "en": "The running training job ('{0}') cannot be {1}. This is only possible in completed, failed, or canceled state.",
   "es": "El trabajo de entrenamiento en curso ('{0}') no se puede {1}. Solo es posible en estado completado, fallido o cancelado.",
   "ja": "実行中の学習ジョブ('{0}')は {1} できません。完了/失敗/キャンセル状態でのみ可能です。",
   "ko": "진행 중인 학습 잡('{0}')은 {1}할 수 없습니다. 완료/실패/취소 상태에서만 가능합니다.",
   "re": "^진행\\ 중인\\ 학습\\ 잡\\('(.+?)'\\)은\\ (.+?)할\\ 수\\ 없습니다\\.\\ 완료/실패/취소\\ 상태에서만\\ 가능합니다\\.$",
   "zh": "正在运行的训练作业('{0}')无法{1}。只有在已完成/失败/已取消状态下才可以。"
  },
  {
   "en": "Failed to clean up attachments: {0}",
   "es": "Error al limpiar los adjuntos: {0}",
   "ja": "添付ファイルの整理に失敗しました: {0}",
   "ko": "첨부 정리 실패: {0}",
   "re": "^첨부\\ 정리\\ 실패:\\ (.+?)$",
   "zh": "清理附件失败:{0}"
  },
  {
   "en": "Attachment relay failed (HTTP {0})",
   "es": "Error en la retransmisión del adjunto (HTTP {0})",
   "ja": "添付ファイルの中継に失敗しました(HTTP {0})",
   "ko": "첨부 중계 실패(HTTP {0})",
   "re": "^첨부\\ 중계\\ 실패\\(HTTP\\ (.+?)\\)$",
   "zh": "附件中转失败(HTTP {0})"
  },
  {
   "en": "Attachment relay failed: {0}",
   "es": "Error en la retransmisión del adjunto: {0}",
   "ja": "添付ファイルの中継に失敗しました: {0}",
   "ko": "첨부 중계 실패: {0}",
   "re": "^첨부\\ 중계\\ 실패:\\ (.+?)$",
   "zh": "附件中转失败:{0}"
  },
  {
   "en": "Attachment '{0}' was not found.",
   "es": "No se encontró el adjunto '{0}'.",
   "ja": "添付ファイル '{0}' が見つかりません。",
   "ko": "첨부 파일 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^첨부\\ 파일\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到附件 '{0}'。"
  },
  {
   "en": "Cannot save the attachment: {0}",
   "es": "No se puede guardar el adjunto: {0}",
   "ja": "添付ファイルを保存できません: {0}",
   "ko": "첨부 파일을 저장할 수 없습니다: {0}",
   "re": "^첨부\\ 파일을\\ 저장할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法保存附件:{0}"
  },
  {
   "en": "The attachment was not found or is already attached to another message: {0}",
   "es": "No se encontró el adjunto o ya está adjunto a otro mensaje: {0}",
   "ja": "添付ファイルが見つからないか、すでに別のメッセージに添付されています: {0}",
   "ko": "첨부 파일을 찾을 수 없거나 이미 다른 메시지에 붙었습니다: {0}",
   "re": "^첨부\\ 파일을\\ 찾을\\ 수\\ 없거나\\ 이미\\ 다른\\ 메시지에\\ 붙었습니다:\\ (.+?)$",
   "zh": "未找到附件,或其已附加到其他消息:{0}"
  },
  {
   "en": "No more than {0} attachments are allowed.",
   "es": "No se permiten más de {0} adjuntos.",
   "ja": "添付ファイルは {0} 個を超えられません。",
   "ko": "첨부는 {0}개를 넘을 수 없습니다.",
   "re": "^첨부는\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "附件不能超过 {0} 个。"
  },
  {
   "en": "You can upload up to {0} attachments per day.",
   "es": "Puede subir hasta {0} adjuntos por día.",
   "ja": "添付ファイルは 1 日 {0} 個までアップロードできます。",
   "ko": "첨부는 하루 {0}개까지 올릴 수 있습니다.",
   "re": "^첨부는\\ 하루\\ (.+?)개까지\\ 올릴\\ 수\\ 있습니다\\.$",
   "zh": "每天最多可上传 {0} 个附件。"
  },
  {
   "en": "The vector for chunk '{0}' was not found.",
   "es": "No se encontró el vector del fragmento '{0}'.",
   "ja": "チャンク '{0}' のベクトルが見つかりません。",
   "ko": "청크 '{0}' 의 벡터를 찾을 수 없습니다.",
   "re": "^청크\\ '(.+?)'\\ 의\\ 벡터를\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到分块 '{0}' 的向量。"
  },
  {
   "en": "A single chunk exceeds {0} bytes. Please split it into paragraphs.",
   "es": "Un fragmento supera los {0} bytes. Divídalo en párrafos.",
   "ja": "チャンク 1 つが {0} バイトを超えています。段落を分けてください。",
   "ko": "청크 하나가 {0}바이트를 넘습니다. 단락을 나눠 주세요.",
   "re": "^청크\\ 하나가\\ (.+?)바이트를\\ 넘습니다\\.\\ 단락을\\ 나눠\\ 주세요\\.$",
   "zh": "单个分块超过 {0} 字节。请拆分段落。"
  },
  {
   "en": "Failed to retrieve the vulnerability list: {0}",
   "es": "No se pudo obtener la lista de vulnerabilidades: {0}",
   "ja": "脆弱性一覧を取得できませんでした: {0}",
   "ko": "취약점 목록을 가져오지 못했습니다: {0}",
   "re": "^취약점\\ 목록을\\ 가져오지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取漏洞列表:{0}"
  },
  {
   "en": "Catalog item '{0}' cannot be deleted because resources reference it.",
   "es": "No se puede eliminar el elemento de catálogo '{0}' porque hay recursos que lo referencian.",
   "ja": "カタログ項目 '{0}' を参照するリソースがあるため削除できません。",
   "ko": "카탈로그 항목 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^카탈로그\\ 항목\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用目录项 '{0}' 的资源,无法删除。"
  },
  {
   "en": "Catalog item '{0}' was not found.",
   "es": "No se encontró el elemento de catálogo '{0}'.",
   "ja": "カタログ項目 '{0}' が見つかりません。",
   "ko": "카탈로그 항목 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^카탈로그\\ 항목\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到目录项 '{0}'。"
  },
  {
   "en": "Connector '{0}' points to node '{1}', which is not in the graph.",
   "es": "El conector '{0}' apunta al nodo '{1}', que no está en el grafo.",
   "ja": "コネクター '{0}' がグラフにないノード '{1}' を指しています。",
   "ko": "커넥터 '{0}' 가 그래프에 없는 노드 '{1}' 를 가리킵니다.",
   "re": "^커넥터\\ '(.+?)'\\ 가\\ 그래프에\\ 없는\\ 노드\\ '(.+?)'\\ 를\\ 가리킵니다\\.$",
   "zh": "连接器 '{0}' 指向了图中不存在的节点 '{1}'。"
  },
  {
   "en": "Failed to look up the commit: {0}",
   "es": "No se pudo consultar el commit: {0}",
   "ja": "コミットを取得できませんでした: {0}",
   "ko": "커밋을 조회하지 못했습니다: {0}",
   "re": "^커밋을\\ 조회하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法查询提交:{0}"
  },
  {
   "en": "Failed to commit: {0}",
   "es": "Error al hacer commit: {0}",
   "ja": "コミットできませんでした: {0}",
   "ko": "커밋하지 못했습니다: {0}",
   "re": "^커밋하지\\ 못했습니다:\\ (.+?)$",
   "zh": "提交失败:{0}"
  },
  {
   "en": "Query execution failed: {0}",
   "es": "Error al ejecutar la consulta: {0}",
   "ja": "クエリの実行に失敗しました: {0}",
   "ko": "쿼리 실행 실패: {0}",
   "re": "^쿼리\\ 실행\\ 실패:\\ (.+?)$",
   "zh": "查询执行失败:{0}"
  },
  {
   "en": "Two widgets of different sizes ({0}×{1}, {2}×{3}) cannot be swapped.",
   "es": "No se pueden intercambiar dos widgets de distinto tamaño ({0}×{1}, {2}×{3}).",
   "ja": "サイズの異なる 2 つのウィジェット({0}×{1}、{2}×{3})は入れ替えられません。",
   "ko": "크기가 다른 두 위젯({0}×{1}, {2}×{3})은 교환할 수 없습니다.",
   "re": "^크기가\\ 다른\\ 두\\ 위젯\\((.+?)×(.+?),\\ (.+?)×(.+?)\\)은\\ 교환할\\ 수\\ 없습니다\\.$",
   "zh": "大小不同的两个小部件({0}×{1}、{2}×{3})无法互换。"
  },
  {
   "en": "Failed to update the client ({0}): {1}",
   "es": "Error al actualizar el cliente ({0}): {1}",
   "ja": "クライアントの更新に失敗しました({0}): {1}",
   "ko": "클라이언트 갱신 실패({0}): {1}",
   "re": "^클라이언트\\ 갱신\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "更新客户端失败({0}):{1}"
  },
  {
   "en": "Failed to create the client ({0}): {1}",
   "es": "Error al crear el cliente ({0}): {1}",
   "ja": "クライアントの作成に失敗しました({0}): {1}",
   "ko": "클라이언트 생성 실패({0}): {1}",
   "re": "^클라이언트\\ 생성\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "创建客户端失败({0}):{1}"
  },
  {
   "en": "Failed to look up the client secret ({0})",
   "es": "Error al consultar el secreto del cliente ({0})",
   "ja": "クライアントシークレットの取得に失敗しました({0})",
   "ko": "클라이언트 시크릿 조회 실패({0})",
   "re": "^클라이언트\\ 시크릿\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询客户端密钥失败({0})"
  },
  {
   "en": "Failed to look up the client ({0})",
   "es": "Error al consultar el cliente ({0})",
   "ja": "クライアントの取得に失敗しました({0})",
   "ko": "클라이언트 조회 실패({0})",
   "re": "^클라이언트\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "查询客户端失败({0})"
  },
  {
   "en": "Cluster '{0}' was not found.",
   "es": "No se encontró el clúster '{0}'.",
   "ja": "クラスター '{0}' が見つかりません。",
   "ko": "클러스터 '{0}' 를 찾을 수 없습니다.",
   "re": "^클러스터\\ '(.+?)'\\ 를\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到集群 '{0}'。"
  },
  {
   "en": "No kubeconfig is registered for cluster '{0}'.",
   "es": "No hay ningún kubeconfig registrado para el clúster '{0}'.",
   "ja": "クラスター '{0}' に kubeconfig が登録されていません。",
   "ko": "클러스터 '{0}' 에 kubeconfig 가 등록되지 않았습니다.",
   "re": "^클러스터\\ '(.+?)'\\ 에\\ kubeconfig\\ 가\\ 등록되지\\ 않았습니다\\.$",
   "zh": "集群 '{0}' 未注册 kubeconfig。"
  },
  {
   "en": "Cluster '{0}' is the last available cluster of the system-managed project and cannot be removed.",
   "es": "El clúster '{0}' es el último clúster disponible del proyecto administrado por el sistema y no se puede quitar.",
   "ja": "クラスター '{0}' はシステム管理プロジェクトの最後の利用可能なクラスターのため、削除できません。",
   "ko": "클러스터 '{0}' 은(는) 시스템 관리 프로젝트의 마지막 사용 가능 클러스터라 뺄 수 없습니다.",
   "re": "^클러스터\\ '(.+?)'\\ 은\\(는\\)\\ 시스템\\ 관리\\ 프로젝트의\\ 마지막\\ 사용\\ 가능\\ 클러스터라\\ 뺄\\ 수\\ 없습니다\\.$",
   "zh": "集群 '{0}' 是系统管理项目的最后一个可用集群,无法移除。"
  },
  {
   "en": "Cluster '{0}' is the default cluster of this project and cannot be removed.",
   "es": "El clúster '{0}' es el clúster predeterminado de este proyecto y no se puede quitar.",
   "ja": "クラスター '{0}' はこのプロジェクトのデフォルトクラスターのため、削除できません。",
   "ko": "클러스터 '{0}' 은(는) 이 프로젝트의 기본 클러스터라 뺄 수 없습니다.",
   "re": "^클러스터\\ '(.+?)'\\ 은\\(는\\)\\ 이\\ 프로젝트의\\ 기본\\ 클러스터라\\ 뺄\\ 수\\ 없습니다\\.$",
   "zh": "集群 '{0}' 是此项目的默认集群,无法移除。"
  },
  {
   "en": "Cluster '{0}' already exists.",
   "es": "El clúster '{0}' ya existe.",
   "ja": "クラスター '{0}' はすでに存在します。",
   "ko": "클러스터 '{0}' 은(는) 이미 존재합니다.",
   "re": "^클러스터\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 존재합니다\\.$",
   "zh": "集群 '{0}' 已存在。"
  },
  {
   "en": "Cluster '{0}' cannot be deleted because projects or workspaces reference it.",
   "es": "No se puede eliminar el clúster '{0}' porque hay proyectos o espacios de trabajo que lo referencian.",
   "ja": "クラスター '{0}' を参照するプロジェクトまたはワークスペースがあるため削除できません。",
   "ko": "클러스터 '{0}' 을(를) 참조하는 프로젝트 또는 워크스페이스가 있어 삭제할 수 없습니다.",
   "re": "^클러스터\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 프로젝트\\ 또는\\ 워크스페이스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用集群 '{0}' 的项目或工作区,无法删除。"
  },
  {
   "en": "Cluster '{0}' was not found.",
   "es": "No se encontró el clúster '{0}'.",
   "ja": "クラスター '{0}' が見つかりません。",
   "ko": "클러스터 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^클러스터\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到集群 '{0}'。"
  },
  {
   "en": "Cluster management service response {0}",
   "es": "Respuesta del servicio de administración de clústeres {0}",
   "ja": "クラスター管理サービスの応答 {0}",
   "ko": "클러스터 관리 서비스 응답 {0}",
   "re": "^클러스터\\ 관리\\ 서비스\\ 응답\\ (.+?)$",
   "zh": "集群管理服务响应 {0}"
  },
  {
   "en": "Failed to connect to the cluster management service: {0}",
   "es": "Error al conectar con el servicio de administración de clústeres: {0}",
   "ja": "クラスター管理サービスへの接続に失敗しました: {0}",
   "ko": "클러스터 관리 서비스에 연결하지 못했습니다: {0}",
   "re": "^클러스터\\ 관리\\ 서비스에\\ 연결하지\\ 못했습니다:\\ (.+?)$",
   "zh": "连接集群管理服务失败:{0}"
  },
  {
   "en": "Cannot connect to the cluster management service: {0}",
   "es": "No se puede conectar con el servicio de administración de clústeres: {0}",
   "ja": "クラスター管理サービスに接続できません: {0}",
   "ko": "클러스터 관리 서비스에 연결할 수 없습니다: {0}",
   "re": "^클러스터\\ 관리\\ 서비스에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到集群管理服务:{0}"
  },
  {
   "en": "Failed to read cluster workloads: {0}",
   "es": "No se pudieron leer las cargas de trabajo del clúster: {0}",
   "ja": "クラスターのワークロードを読み取れませんでした: {0}",
   "ko": "클러스터 워크로드를 읽지 못했습니다: {0}",
   "re": "^클러스터\\ 워크로드를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取集群工作负载:{0}"
  },
  {
   "en": "Failed to get cluster connection information ({0}).",
   "es": "No se pudo obtener la información de conexión del clúster ({0}).",
   "ja": "クラスター接続情報を取得できませんでした({0})。",
   "ko": "클러스터 접속 정보를 가져오지 못했습니다({0}).",
   "re": "^클러스터\\ 접속\\ 정보를\\ 가져오지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "无法获取集群连接信息({0})。"
  },
  {
   "en": "Failed to read cluster information ({0}).",
   "es": "No se pudo leer la información del clúster ({0}).",
   "ja": "クラスター情報を読み取れませんでした({0})。",
   "ko": "클러스터 정보를 읽지 못했습니다({0}).",
   "re": "^클러스터\\ 정보를\\ 읽지\\ 못했습니다\\((.+?)\\)\\.$",
   "zh": "无法读取集群信息({0})。"
  },
  {
   "en": "Cluster call failed: {0}: {1}",
   "es": "Error al llamar al clúster: {0}: {1}",
   "ja": "クラスターの呼び出しに失敗しました: {0}: {1}",
   "ko": "클러스터 호출 실패: {0}: {1}",
   "re": "^클러스터\\ 호출\\ 실패:\\ (.+?):\\ (.+?)$",
   "zh": "调用集群失败:{0}:{1}"
  },
  {
   "en": "Failed to read the cluster: {0}",
   "es": "No se pudo leer el clúster: {0}",
   "ja": "クラスターを読み取れませんでした: {0}",
   "ko": "클러스터를 읽지 못했습니다: {0}",
   "re": "^클러스터를\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取集群:{0}"
  },
  {
   "en": "The cluster has no StorageClass '{0}'. Check that it is a StorageClass of a cluster assigned to the project.",
   "es": "El clúster no tiene el StorageClass '{0}'. Compruebe que sea un StorageClass de un clúster asignado al proyecto.",
   "ja": "クラスターに StorageClass '{0}' がありません。プロジェクトに割り当てられたクラスターの StorageClass か確認してください。",
   "ko": "클러스터에 StorageClass '{0}' 이 없습니다. 프로젝트에 할당된 클러스터의 StorageClass 인지 확인하세요.",
   "re": "^클러스터에\\ StorageClass\\ '(.+?)'\\ 이\\ 없습니다\\.\\ 프로젝트에\\ 할당된\\ 클러스터의\\ StorageClass\\ 인지\\ 확인하세요\\.$",
   "zh": "集群中没有 StorageClass '{0}'。请确认它是分配给项目的集群的 StorageClass。"
  },
  {
   "en": "The cluster has no namespace '{0}'. Create it first, then register it.",
   "es": "El clúster no tiene el espacio de nombres '{0}'. Créelo primero y luego regístrelo.",
   "ja": "クラスターにネームスペース '{0}' がありません。先に作成してから登録してください。",
   "ko": "클러스터에 네임스페이스 '{0}' 가 없습니다. 먼저 만든 뒤 등록하세요.",
   "re": "^클러스터에\\ 네임스페이스\\ '(.+?)'\\ 가\\ 없습니다\\.\\ 먼저\\ 만든\\ 뒤\\ 등록하세요\\.$",
   "zh": "集群中没有命名空间 '{0}'。请先创建,再进行注册。"
  },
  {
   "en": "Cannot connect to the cluster: {0}",
   "es": "No se puede conectar con el clúster: {0}",
   "ja": "クラスターに接続できません: {0}",
   "ko": "클러스터에 연결할 수 없습니다: {0}",
   "re": "^클러스터에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到集群:{0}"
  },
  {
   "en": "The tag '{0}' is already attached to another version.",
   "es": "La etiqueta '{0}' ya está asignada a otra versión.",
   "ja": "タグ '{0}' はすでに別のバージョンに付いています。",
   "ko": "태그 '{0}' 는 이미 다른 버전에 붙어 있습니다.",
   "re": "^태그\\ '(.+?)'\\ 는\\ 이미\\ 다른\\ 버전에\\ 붙어\\ 있습니다\\.$",
   "zh": "标签 '{0}' 已附加到其他版本。"
  },
  {
   "en": "You can add up to {0} tags.",
   "es": "Puede añadir hasta {0} etiquetas.",
   "ja": "タグは {0} 個まで付けられます。",
   "ko": "태그는 {0}개까지 달 수 있습니다.",
   "re": "^태그는\\ (.+?)개까지\\ 달\\ 수\\ 있습니다\\.$",
   "zh": "最多可添加 {0} 个标签。"
  },
  {
   "en": "A tag cannot exceed {0} characters: {1}…",
   "es": "Una etiqueta no puede superar los {0} caracteres: {1}…",
   "ja": "タグは {0} 文字を超えられません: {1}…",
   "ko": "태그는 {0}자를 넘을 수 없습니다: {1}…",
   "re": "^태그는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다:\\ (.+?)…$",
   "zh": "标签不能超过 {0} 个字符:{1}…"
  },
  {
   "en": "Test set '{0}' was not found.",
   "es": "No se encontró el conjunto de pruebas '{0}'.",
   "ja": "テストセット '{0}' が見つかりません。",
   "ko": "테스트 세트 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^테스트\\ 세트\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到测试集 '{0}'。"
  },
  {
   "en": "Text cannot exceed {0}KB.",
   "es": "El texto no puede superar {0}KB.",
   "ja": "テキストは {0}KB を超えられません。",
   "ko": "텍스트는 {0}KB 를 넘을 수 없습니다.",
   "re": "^텍스트는\\ (.+?)KB\\ 를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "文本不能超过 {0}KB。"
  },
  {
   "en": "Failed to create the template repository: {0}",
   "es": "No se pudo crear el repositorio de plantillas: {0}",
   "ja": "テンプレートリポジトリを作成できませんでした: {0}",
   "ko": "템플릿 저장소를 만들지 못했습니다: {0}",
   "re": "^템플릿\\ 저장소를\\ 만들지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法创建模板仓库:{0}"
  },
  {
   "en": "Failed to update the template repository: {0}",
   "es": "No se pudo actualizar el repositorio de plantillas: {0}",
   "ja": "テンプレートリポジトリを更新できませんでした: {0}",
   "ko": "템플릿 저장소를 업데이트하지 못했습니다: {0}",
   "re": "^템플릿\\ 저장소를\\ 업데이트하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法更新模板仓库:{0}"
  },
  {
   "en": "Token exchange failed ({0}): {1}",
   "es": "Error en el intercambio de tokens ({0}): {1}",
   "ja": "トークン交換に失敗しました({0}): {1}",
   "ko": "토큰 교환 실패({0}): {1}",
   "re": "^토큰\\ 교환\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "令牌交换失败({0}):{1}"
  },
  {
   "en": "Token issuance failed ({0}): {1}",
   "es": "Error al emitir el token ({0}): {1}",
   "ja": "トークン発行に失敗しました({0}): {1}",
   "ko": "토큰 발급 실패({0}): {1}",
   "re": "^토큰\\ 발급\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "令牌签发失败({0}):{1}"
  },
  {
   "en": "Topic '{0}' was not found.",
   "es": "No se encontró el tema '{0}'.",
   "ja": "トピック '{0}' が見つかりません。",
   "ko": "토픽 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^토픽\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到主题 '{0}'。"
  },
  {
   "en": "Cannot connect to the trace store: {0}",
   "es": "No se puede conectar con el almacén de trazas: {0}",
   "ja": "トレースストアに接続できません: {0}",
   "ko": "트레이스 저장소에 연결할 수 없습니다: {0}",
   "re": "^트레이스\\ 저장소에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到追踪存储:{0}"
  },
  {
   "en": "Trigger failed ({0}): {1}",
   "es": "Error del disparador ({0}): {1}",
   "ja": "トリガーに失敗しました({0}): {1}",
   "ko": "트리거 실패({0}): {1}",
   "re": "^트리거\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "触发失败({0}):{1}"
  },
  {
   "en": "Trigger call failed: {0}",
   "es": "Error al llamar al disparador: {0}",
   "ja": "トリガーの呼び出しに失敗しました: {0}",
   "ko": "트리거 호출 실패: {0}",
   "re": "^트리거\\ 호출\\ 실패:\\ (.+?)$",
   "zh": "触发器调用失败:{0}"
  },
  {
   "en": "Parameter '{0}' accepts only one file.",
   "es": "El parámetro '{0}' solo acepta un archivo.",
   "ja": "パラメーター '{0}' はファイルを 1 つだけ受け付けます。",
   "ko": "파라미터 '{0}' 는 파일 하나만 받습니다.",
   "re": "^파라미터\\ '(.+?)'\\ 는\\ 파일\\ 하나만\\ 받습니다\\.$",
   "zh": "参数 '{0}' 只接受一个文件。"
  },
  {
   "en": "Parameter '{0}' cannot have more than {1} files.",
   "es": "El parámetro '{0}' no puede tener más de {1} archivos.",
   "ja": "パラメーター '{0}' のファイルは {1} 個を超えられません。",
   "ko": "파라미터 '{0}' 의 파일은 {1}개를 넘을 수 없습니다.",
   "re": "^파라미터\\ '(.+?)'\\ 의\\ 파일은\\ (.+?)개를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "参数 '{0}' 的文件不能超过 {1} 个。"
  },
  {
   "en": "The parameter key '{0}' is duplicated.",
   "es": "La clave (key) del parámetro '{0}' está duplicada.",
   "ja": "パラメーター key '{0}' が重複しています。",
   "ko": "파라미터 key '{0}' 이(가) 중복되었습니다.",
   "re": "^파라미터\\ key\\ '(.+?)'\\ 이\\(가\\)\\ 중복되었습니다\\.$",
   "zh": "参数 key '{0}' 重复。"
  },
  {
   "en": "A parameter key cannot exceed {0} characters.",
   "es": "La clave (key) de un parámetro no puede superar los {0} caracteres.",
   "ja": "パラメーター key は {0} 文字を超えられません。",
   "ko": "파라미터 key 는 {0}자를 넘을 수 없습니다.",
   "re": "^파라미터\\ key\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "参数 key 不能超过 {0} 个字符。"
  },
  {
   "en": "A parameter value cannot exceed {0} characters.",
   "es": "El valor (value) de un parámetro no puede superar los {0} caracteres.",
   "ja": "パラメーター value は {0} 文字を超えられません。",
   "ko": "파라미터 value 는 {0}자를 넘을 수 없습니다.",
   "re": "^파라미터\\ value\\ 는\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "参数 value 不能超过 {0} 个字符。"
  },
  {
   "en": "There cannot be more than {0} parameters.",
   "es": "No puede haber más de {0} parámetros.",
   "ja": "パラメーターは {0} 件を超えられません。",
   "ko": "파라미터는 {0}건을 넘을 수 없습니다.",
   "re": "^파라미터는\\ (.+?)건을\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "参数不能超过 {0} 项。"
  },
  {
   "en": "The actual file for '{0}' is not in the repository.",
   "es": "El contenido real del archivo '{0}' no está en el repositorio.",
   "ja": "ファイル '{0}' の実体がリポジトリにありません。",
   "ko": "파일 '{0}' 의 실물이 저장소에 없습니다.",
   "re": "^파일\\ '(.+?)'\\ 의\\ 실물이\\ 저장소에\\ 없습니다\\.$",
   "zh": "仓库中没有文件 '{0}' 的实际内容。"
  },
  {
   "en": "File '{0}' does not exist.",
   "es": "El archivo '{0}' no existe.",
   "ja": "ファイル '{0}' がありません。",
   "ko": "파일 '{0}' 이 없습니다.",
   "re": "^파일\\ '(.+?)'\\ 이\\ 없습니다\\.$",
   "zh": "文件 '{0}' 不存在。"
  },
  {
   "en": "File '{0}' exceeds the limit ({1} MB).",
   "es": "El archivo '{0}' supera el límite ({1} MB).",
   "ja": "ファイル '{0}' が上限({1} MB)を超えています。",
   "ko": "파일 '{0}' 이(가) 상한({1} MB)을 넘습니다.",
   "re": "^파일\\ '(.+?)'\\ 이\\(가\\)\\ 상한\\((.+?)\\ MB\\)을\\ 넘습니다\\.$",
   "zh": "文件 '{0}' 超过上限({1} MB)。"
  },
  {
   "en": "Failed to download file {0}: {1}",
   "es": "No se pudo descargar el archivo {0}: {1}",
   "ja": "ファイル {0} を取得できませんでした: {1}",
   "ko": "파일 {0} 을(를) 받지 못했습니다: {1}",
   "re": "^파일\\ (.+?)\\ 을\\(를\\)\\ 받지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法获取文件 {0}:{1}"
  },
  {
   "en": "Failed to write the file: {0}",
   "es": "No se pudo escribir el archivo: {0}",
   "ja": "ファイルを書き込めませんでした: {0}",
   "ko": "파일을 쓰지 못했습니다: {0}",
   "re": "^파일을\\ 쓰지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法写入文件:{0}"
  },
  {
   "en": "Failed to move the file: {0}",
   "es": "No se pudo mover el archivo: {0}",
   "ja": "ファイルを移動できませんでした: {0}",
   "ko": "파일을 옮기지 못했습니다: {0}",
   "re": "^파일을\\ 옮기지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法移动文件:{0}"
  },
  {
   "en": "Failed to read the file ({0}): {1}",
   "es": "No se pudo leer el archivo ({0}): {1}",
   "ja": "ファイルを読み取れませんでした({0}): {1}",
   "ko": "파일을 읽지 못했습니다({0}): {1}",
   "re": "^파일을\\ 읽지\\ 못했습니다\\((.+?)\\):\\ (.+?)$",
   "zh": "无法读取文件({0}):{1}"
  },
  {
   "en": "Failed to read the file: {0}",
   "es": "No se pudo leer el archivo: {0}",
   "ja": "ファイルを読み取れませんでした: {0}",
   "ko": "파일을 읽지 못했습니다: {0}",
   "re": "^파일을\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法读取文件:{0}"
  },
  {
   "en": "Failed to save the file: {0}",
   "es": "No se pudo guardar el archivo: {0}",
   "ja": "ファイルを保存できませんでした: {0}",
   "ko": "파일을 저장하지 못했습니다: {0}",
   "re": "^파일을\\ 저장하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法保存文件:{0}"
  },
  {
   "en": "Failed to delete the file: {0}",
   "es": "No se pudo eliminar el archivo: {0}",
   "ja": "ファイルを削除できませんでした: {0}",
   "ko": "파일을 지우지 못했습니다: {0}",
   "re": "^파일을\\ 지우지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法删除文件:{0}"
  },
  {
   "en": "File not found: {0}",
   "es": "No se encontró el archivo: {0}",
   "ja": "ファイルが見つかりません: {0}",
   "ko": "파일을 찾을 수 없습니다: {0}",
   "re": "^파일을\\ 찾을\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "未找到文件:{0}"
  },
  {
   "en": "Too many files (limit {0}) — download directly from the bucket.",
   "es": "Hay demasiados archivos (límite de {0}): descárguelos directamente del bucket.",
   "ja": "ファイルが多すぎます(上限 {0} 個) — バケットから直接ダウンロードしてください。",
   "ko": "파일이 너무 많습니다(상한 {0}개) — 버킷에서 직접 내려받으세요.",
   "re": "^파일이\\ 너무\\ 많습니다\\(상한\\ (.+?)개\\)\\ —\\ 버킷에서\\ 직접\\ 내려받으세요\\.$",
   "zh": "文件过多(上限 {0} 个)— 请直接从存储桶下载。"
  },
  {
   "en": "The file is too large (up to {0}KB).",
   "es": "El archivo es demasiado grande (hasta {0}KB)",
   "ja": "ファイルが大きすぎます({0}KB まで)",
   "ko": "파일이 너무 큽니다 ({0}KB 까지)",
   "re": "^파일이\\ 너무\\ 큽니다\\ \\((.+?)KB\\ 까지\\)$",
   "zh": "文件过大(最大 {0}KB)"
  },
  {
   "en": "The file is too large — a single file can be up to {0}MB.",
   "es": "El archivo es demasiado grande: cada archivo puede tener hasta {0}MB.",
   "ja": "ファイルが大きすぎます — 1 ファイルは {0}MB までアップロードできます。",
   "ko": "파일이 너무 큽니다 — 한 파일은 {0}MB 까지 올릴 수 있습니다.",
   "re": "^파일이\\ 너무\\ 큽니다\\ —\\ 한\\ 파일은\\ (.+?)MB\\ 까지\\ 올릴\\ 수\\ 있습니다\\.$",
   "zh": "文件过大 — 单个文件最大可上传 {0}MB。"
  },
  {
   "en": "The file is too large (max {0}KB).",
   "es": "El archivo es demasiado grande (máx. {0}KB).",
   "ja": "ファイルが大きすぎます(最大 {0}KB)。",
   "ko": "파일이 너무 큽니다(최대 {0}KB).",
   "re": "^파일이\\ 너무\\ 큽니다\\(최대\\ (.+?)KB\\)\\.$",
   "zh": "文件过大(最大 {0}KB)。"
  },
  {
   "en": "The file is too large (max {0}MB) — use the object storage type for large originals.",
   "es": "El archivo es demasiado grande (máx. {0}MB): para originales de gran tamaño, use el tipo de almacenamiento de objetos.",
   "ja": "ファイルが大きすぎます(最大 {0}MB) — 大容量の元データにはオブジェクトストレージ種別を使用してください。",
   "ko": "파일이 너무 큽니다(최대 {0}MB) — 대용량 원본은 오브젝트 스토리지 유형을 쓰세요.",
   "re": "^파일이\\ 너무\\ 큽니다\\(최대\\ (.+?)MB\\)\\ —\\ 대용량\\ 원본은\\ 오브젝트\\ 스토리지\\ 유형을\\ 쓰세요\\.$",
   "zh": "文件过大(最大 {0}MB)— 大容量原始数据请使用对象存储类型。"
  },
  {
   "en": "The file is too large (max {0}MB).",
   "es": "El archivo es demasiado grande (máx. {0}MB).",
   "ja": "ファイルが大きすぎます(最大 {0}MB)。",
   "ko": "파일이 너무 큽니다(최대 {0}MB).",
   "re": "^파일이\\ 너무\\ 큽니다\\(최대\\ (.+?)MB\\)\\.$",
   "zh": "文件过大(最大 {0}MB)。"
  },
  {
   "en": "The file exceeds the limit ({0}MB).",
   "es": "El archivo supera el límite ({0}MB).",
   "ja": "ファイルが上限({0}MB)を超えています。",
   "ko": "파일이 상한({0}MB)을 넘습니다.",
   "re": "^파일이\\ 상한\\((.+?)MB\\)을\\ 넘습니다\\.$",
   "zh": "文件超过上限({0}MB)。"
  },
  {
   "en": "File does not exist: {0}",
   "es": "El archivo no existe: {0}",
   "ja": "ファイルがありません: {0}",
   "ko": "파일이 없습니다: {0}",
   "re": "^파일이\\ 없습니다:\\ (.+?)$",
   "zh": "文件不存在:{0}"
  },
  {
   "en": "Failed to start the patch branch build: {0}",
   "es": "No se pudo iniciar la compilación de la rama de parche: {0}",
   "ja": "パッチブランチのビルドを開始できませんでした: {0}",
   "ko": "패치 브랜치 빌드를 시작하지 못했습니다: {0}",
   "re": "^패치\\ 브랜치\\ 빌드를\\ 시작하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法启动补丁分支构建:{0}"
  },
  {
   "en": "Pack {0} default instructions",
   "es": "Instrucciones predeterminadas del paquete {0}",
   "ja": "パック {0} の既定指示",
   "ko": "팩 {0} 기본 지침",
   "re": "^팩\\ (.+?)\\ 기본\\ 지침$",
   "zh": "包 {0} 默认指令"
  },
  {
   "en": "Could not find the commit for pack source {0}@{1}.",
   "es": "No se encontró el commit de la fuente de paquete {0}@{1}.",
   "ja": "パックソース {0}@{1} のコミットが見つかりませんでした。",
   "ko": "팩 소스 {0}@{1} 의 커밋을 찾지 못했습니다.",
   "re": "^팩\\ 소스\\ (.+?)@(.+?)\\ 의\\ 커밋을\\ 찾지\\ 못했습니다\\.$",
   "zh": "未找到包源 {0}@{1} 的提交。"
  },
  {
   "en": "The pack agent key is invalid: {0}",
   "es": "La clave (key) del agente del paquete no es válida: {0}",
   "ja": "パックエージェント key が正しくありません: {0}",
   "ko": "팩 에이전트 key 가 올바르지 않습니다: {0}",
   "re": "^팩\\ 에이전트\\ key\\ 가\\ 올바르지\\ 않습니다:\\ (.+?)$",
   "zh": "包智能体 key 无效:{0}"
  },
  {
   "en": "Pack agent dev environment ({0}/{1}): {2}",
   "es": "Entorno de desarrollo del agente del paquete ({0}/{1}): {2}",
   "ja": "パックエージェント開発環境({0}/{1}): {2}",
   "ko": "팩 에이전트 개발환경({0}/{1}): {2}",
   "re": "^팩\\ 에이전트\\ 개발환경\\((.+?)/(.+?)\\):\\ (.+?)$",
   "zh": "包智能体开发环境({0}/{1}):{2}"
  },
  {
   "en": "Failed to pull the pack image ({0}): {1}",
   "es": "No se pudo obtener la imagen del paquete ({0}): {1}",
   "ja": "パックイメージを取得できませんでした({0}): {1}",
   "ko": "팩 이미지를 받지 못했습니다({0}): {1}",
   "re": "^팩\\ 이미지를\\ 받지\\ 못했습니다\\((.+?)\\):\\ (.+?)$",
   "zh": "无法拉取包镜像({0}):{1}"
  },
  {
   "en": "{0} is missing from the pack image or could not be read: {1}",
   "es": "{0} no existe en la imagen del paquete o no se pudo leer: {1}",
   "ja": "パックイメージに {0} がないか、読み取れませんでした: {1}",
   "ko": "팩 이미지에 {0} 가 없거나 읽지 못했습니다: {1}",
   "re": "^팩\\ 이미지에\\ (.+?)\\ 가\\ 없거나\\ 읽지\\ 못했습니다:\\ (.+?)$",
   "zh": "包镜像中没有 {0} 或无法读取:{1}"
  },
  {
   "en": "Failed to apply the edit to the deployment repository: {0}",
   "es": "No se pudo aplicar la edición al repositorio de despliegue: {0}",
   "ja": "編集をデプロイリポジトリに反映できませんでした: {0}",
   "ko": "편집을 배포 저장소에 반영하지 못했습니다: {0}",
   "re": "^편집을\\ 배포\\ 저장소에\\ 반영하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法将编辑应用到部署仓库:{0}"
  },
  {
   "en": "Evaluation set '{0}' was not found.",
   "es": "No se encontró el conjunto de evaluación '{0}'.",
   "ja": "評価セット '{0}' が見つかりません。",
   "ko": "평가 세트 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^평가\\ 세트\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到评估集 '{0}'。"
  },
  {
   "en": "An evaluation set can have up to {0} cases.",
   "es": "Un conjunto de evaluación puede tener hasta {0} casos.",
   "ja": "評価セットのケースは {0} 個までです。",
   "ko": "평가 세트의 케이스는 {0}개까지입니다.",
   "re": "^평가\\ 세트의\\ 케이스는\\ (.+?)개까지입니다\\.$",
   "zh": "评估集最多包含 {0} 个用例。"
  },
  {
   "en": "Evaluation run '{0}' was not found.",
   "es": "No se encontró la ejecución de evaluación '{0}'.",
   "ja": "評価実行 '{0}' が見つかりません。",
   "ko": "평가 실행 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^평가\\ 실행\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到评估运行 '{0}'。"
  },
  {
   "en": "Evaluation case '{0}' was not found.",
   "es": "No se encontró el caso de evaluación '{0}'.",
   "ja": "評価ケース '{0}' が見つかりません。",
   "ko": "평가 케이스 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^평가\\ 케이스\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到评估用例 '{0}'。"
  },
  {
   "en": "Port connection failed: {0}",
   "es": "Error de conexión al puerto: {0}",
   "ja": "ポート接続に失敗しました: {0}",
   "ko": "포트 연결에 실패했습니다: {0}",
   "re": "^포트\\ 연결에\\ 실패했습니다:\\ (.+?)$",
   "zh": "端口连接失败:{0}"
  },
  {
   "en": "Folder '{0}' was not found.",
   "es": "No se encontró la carpeta '{0}'.",
   "ja": "フォルダー '{0}' が見つかりません。",
   "ko": "폴더 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^폴더\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到文件夹 '{0}'。"
  },
  {
   "en": "Failed to create the folder: {0}",
   "es": "Error al crear la carpeta: {0}",
   "ja": "フォルダーの作成に失敗しました: {0}",
   "ko": "폴더 생성 실패: {0}",
   "re": "^폴더\\ 생성\\ 실패:\\ (.+?)$",
   "zh": "创建文件夹失败:{0}"
  },
  {
   "en": "Not a folder: {0}",
   "es": "No es una carpeta: {0}",
   "ja": "フォルダーではありません: {0}",
   "ko": "폴더가 아닙니다: {0}",
   "re": "^폴더가\\ 아닙니다:\\ (.+?)$",
   "zh": "不是文件夹:{0}"
  },
  {
   "en": "Folders can be nested up to {0} levels.",
   "es": "Las carpetas se pueden anidar hasta {0} niveles.",
   "ja": "フォルダーは {0} 階層まで作成できます。",
   "ko": "폴더는 {0}단계까지 만들 수 있습니다.",
   "re": "^폴더는\\ (.+?)단계까지\\ 만들\\ 수\\ 있습니다\\.$",
   "zh": "文件夹最多可创建 {0} 层。"
  },
  {
   "en": "Invalid phenotype name format: {0}",
   "es": "Formato de nombre de fenotipo no válido: {0}",
   "ja": "表現型名の形式エラー: {0}",
   "ko": "표현형 이름 형식 오류: {0}",
   "re": "^표현형\\ 이름\\ 형식\\ 오류:\\ (.+?)$",
   "zh": "表型名称格式错误: {0}"
  },
  {
   "en": "Phenotype names must be 2–40 lowercase letters, digits or _: {0}",
   "es": "El nombre del fenotipo debe tener de 2 a 40 letras minúsculas, dígitos o _: {0}",
   "ja": "表現型名は英小文字・数字・_ の 2~40 文字: {0}",
   "ko": "표현형 이름은 영소문자·숫자·_ 2~40자: {0}",
   "re": "^표현형\\ 이름은\\ 영소문자·숫자·_\\ 2\\~40자:\\ (.+?)$",
   "zh": "表型名称须为 2~40 个小写字母、数字或 _: {0}"
  },
  {
   "en": "You do not have permission to manage project '{0}'. You must have the '{1}' permission or be a member with management permission for this project.",
   "es": "No tiene permiso para administrar el proyecto '{0}'. Debe tener el permiso '{1}' o ser miembro con permiso de administración de este proyecto.",
   "ja": "プロジェクト '{0}' を管理する権限がありません。'{1}' 権限があるか、このプロジェクトの管理権限を持つメンバーである必要があります。",
   "ko": "프로젝트 '{0}' 을(를) 관리할 권한이 없습니다. '{1}' 권한이 있거나 이 프로젝트의 관리 권한을 가진 멤버여야 합니다.",
   "re": "^프로젝트\\ '(.+?)'\\ 을\\(를\\)\\ 관리할\\ 권한이\\ 없습니다\\.\\ '(.+?)'\\ 권한이\\ 있거나\\ 이\\ 프로젝트의\\ 관리\\ 권한을\\ 가진\\ 멤버여야\\ 합니다\\.$",
   "zh": "您无权管理项目 '{0}'。您必须拥有 '{1}' 权限,或是拥有此项目管理权限的成员。"
  },
  {
   "en": "Project '{0}' cannot be deleted because resources reference it.",
   "es": "No se puede eliminar el proyecto '{0}' porque hay recursos que lo referencian.",
   "ja": "プロジェクト '{0}' を参照するリソースがあるため削除できません。",
   "ko": "프로젝트 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^프로젝트\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用项目 '{0}' 的资源,无法删除。"
  },
  {
   "en": "Project '{0}' was not found.",
   "es": "No se encontró el proyecto '{0}'.",
   "ja": "プロジェクト '{0}' が見つかりません。",
   "ko": "프로젝트 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^프로젝트\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到项目 '{0}'。"
  },
  {
   "en": "Member '{1}' of project '{0}' was not found.",
   "es": "No se encontró el miembro '{1}' del proyecto '{0}'.",
   "ja": "プロジェクト '{0}' のメンバー '{1}' が見つかりません。",
   "ko": "프로젝트 '{0}' 의 멤버 '{1}' 을(를) 찾을 수 없습니다.",
   "re": "^프로젝트\\ '(.+?)'\\ 의\\ 멤버\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到项目 '{0}' 的成员 '{1}'。"
  },
  {
   "en": "'{1}' is not in the available clusters of project '{0}'.",
   "es": "'{1}' no está en los clústeres disponibles del proyecto '{0}'.",
   "ja": "プロジェクト '{0}' の利用可能なクラスターに '{1}' がありません。",
   "ko": "프로젝트 '{0}' 의 사용 가능 클러스터에 '{1}' 이(가) 없습니다.",
   "re": "^프로젝트\\ '(.+?)'\\ 의\\ 사용\\ 가능\\ 클러스터에\\ '(.+?)'\\ 이\\(가\\)\\ 없습니다\\.$",
   "zh": "项目 '{0}' 的可用集群中没有 '{1}'。"
  },
  {
   "en": "Creating a project requires the '{0}' Role or the '{1}' permission.",
   "es": "Crear un proyecto requiere el Role '{0}' o el permiso '{1}'.",
   "ja": "プロジェクトの作成には '{0}' Role または '{1}' 権限が必要です。",
   "ko": "프로젝트 생성은 '{0}' Role 또는 '{1}' 권한이 필요합니다.",
   "re": "^프로젝트\\ 생성은\\ '(.+?)'\\ Role\\ 또는\\ '(.+?)'\\ 권한이\\ 필요합니다\\.$",
   "zh": "创建项目需要 '{0}' Role 或 '{1}' 权限。"
  },
  {
   "en": "The project has no '{0}' quota, so it cannot be assigned to members.",
   "es": "El proyecto no tiene cuota '{0}', por lo que no se puede asignar a los miembros.",
   "ja": "プロジェクトに '{0}' クォータがないため、メンバーに割り当てられません。",
   "ko": "프로젝트에 '{0}' 쿼터가 없어 멤버에게 배정할 수 없습니다.",
   "re": "^프로젝트에\\ '(.+?)'\\ 쿼터가\\ 없어\\ 멤버에게\\ 배정할\\ 수\\ 없습니다\\.$",
   "zh": "项目没有 '{0}' 配额,无法分配给成员。"
  },
  {
   "en": "Failed to turn off profile verification ({0}): {1}",
   "es": "Error al desactivar la verificación de perfil ({0}): {1}",
   "ja": "プロフィール確認のオフに失敗しました({0}): {1}",
   "ko": "프로필 확인 끄기 실패({0}): {1}",
   "re": "^프로필\\ 확인\\ 끄기\\ 실패\\((.+?)\\):\\ (.+?)$",
   "zh": "关闭资料确认失败({0}):{1}"
  },
  {
   "en": "Deploys the platform's built-in MCP server as a development environment (internal only, port 8080, /mcp). {0}.",
   "es": "Despliega el servidor MCP integrado de la plataforma como entorno de desarrollo (solo interno, puerto 8080, /mcp). {0}.",
   "ja": "プラットフォーム内蔵の MCP サーバーを開発環境としてデプロイします(内部専用、ポート 8080、/mcp)。{0}。",
   "ko": "플랫폼 내장 MCP 서버를 개발환경으로 배포합니다(내부 전용, 포트 8080, /mcp). {0}.",
   "re": "^플랫폼\\ 내장\\ MCP\\ 서버를\\ 개발환경으로\\ 배포합니다\\(내부\\ 전용,\\ 포트\\ 8080,\\ /mcp\\)\\.\\ (.+?)\\.$",
   "zh": "将平台内置的 MCP 服务器部署为开发环境(仅限内部,端口 8080,/mcp)。{0}。"
  },
  {
   "en": "The platform service request failed ({0}).",
   "es": "Error en la solicitud al servicio de la plataforma ({0}).",
   "ja": "プラットフォームサービスへのリクエストが失敗しました({0})。",
   "ko": "플랫폼 서비스 요청이 실패했습니다({0}).",
   "re": "^플랫폼\\ 서비스\\ 요청이\\ 실패했습니다\\((.+?)\\)\\.$",
   "zh": "平台服务请求失败({0})。"
  },
  {
   "en": "Deployment of platform project {0} (Deployment Management)",
   "es": "Despliegue del proyecto de plataforma {0} (administración de despliegues)",
   "ja": "プラットフォームプロジェクト {0} のデプロイ(デプロイ管理)",
   "ko": "플랫폼 프로젝트 {0} 의 배포(배포 관리)",
   "re": "^플랫폼\\ 프로젝트\\ (.+?)\\ 의\\ 배포\\(배포\\ 관리\\)$",
   "zh": "平台项目 {0} 的部署(部署管理)"
  },
  {
   "en": "This user is not on the platform: {0}",
   "es": "Este usuario no existe en la plataforma: {0}",
   "ja": "プラットフォームにいないユーザーです: {0}",
   "ko": "플랫폼에 없는 사용자입니다: {0}",
   "re": "^플랫폼에\\ 없는\\ 사용자입니다:\\ (.+?)$",
   "zh": "该用户不在平台中:{0}"
  },
  {
   "en": "Playground '{0}' cannot be deleted because resources reference it.",
   "es": "No se puede eliminar el playground '{0}' porque hay recursos que lo referencian.",
   "ja": "プレイグラウンド '{0}' を参照するリソースがあるため削除できません。",
   "ko": "플레이그라운드 '{0}' 을(를) 참조하는 리소스가 있어 삭제할 수 없습니다.",
   "re": "^플레이그라운드\\ '(.+?)'\\ 을\\(를\\)\\ 참조하는\\ 리소스가\\ 있어\\ 삭제할\\ 수\\ 없습니다\\.$",
   "zh": "存在引用 Playground '{0}' 的资源,无法删除。"
  },
  {
   "en": "Playground '{0}' was not found.",
   "es": "No se encontró el playground '{0}'.",
   "ja": "プレイグラウンド '{0}' が見つかりません。",
   "ko": "플레이그라운드 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^플레이그라운드\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到 Playground '{0}'。"
  },
  {
   "en": "Feature '{0}' appears twice.",
   "es": "La característica '{0}' aparece dos veces.",
   "ja": "フィーチャー '{0}' が 2 回あります。",
   "ko": "피처 '{0}' 이 두 번 있습니다.",
   "re": "^피처\\ '(.+?)'\\ 이\\ 두\\ 번\\ 있습니다\\.$",
   "zh": "特征 '{0}' 出现了两次。"
  },
  {
   "en": "Features not in the result of feature view '{0}' v{1}: {2} — materialize again.",
   "es": "Características que no están en el resultado de la vista de características '{0}' v{1}: {2}. Vuelva a materializar.",
   "ja": "フィーチャービュー '{0}' v{1} の結果にないフィーチャー: {2} — 再度マテリアライズしてください。",
   "ko": "피처 뷰 '{0}' v{1} 결과에 없는 피처: {2} — 다시 머티리얼라이즈하세요.",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ v(.+?)\\ 결과에\\ 없는\\ 피처:\\ (.+?)\\ —\\ 다시\\ 머티리얼라이즈하세요\\.$",
   "zh": "特征视图 '{0}' v{1} 的结果中没有这些特征:{2} — 请重新物化。"
  },
  {
   "en": "Feature view '{0}' appears twice.",
   "es": "La vista de características '{0}' aparece dos veces.",
   "ja": "フィーチャービュー '{0}' が 2 回あります。",
   "ko": "피처 뷰 '{0}' 가 두 번 있습니다.",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ 가\\ 두\\ 번\\ 있습니다\\.$",
   "zh": "特征视图 '{0}' 出现了两次。"
  },
  {
   "en": "Feature view '{0}' has not been materialized yet — run it first.",
   "es": "La vista de características '{0}' aún no se ha materializado: ejecútela primero.",
   "ja": "フィーチャービュー '{0}' はまだマテリアライズされていません — 先に実行してください。",
   "ko": "피처 뷰 '{0}' 가 아직 머티리얼라이즈되지 않았습니다 — 먼저 실행하세요.",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ 가\\ 아직\\ 머티리얼라이즈되지\\ 않았습니다\\ —\\ 먼저\\ 실행하세요\\.$",
   "zh": "特征视图 '{0}' 尚未物化 — 请先执行。"
  },
  {
   "en": "Feature view '{0}' is grade {1}, so only its creator and administrators can view the values.",
   "es": "La vista de características '{0}' es de nivel {1}, por lo que solo su creador y los administradores pueden ver los valores.",
   "ja": "フィーチャービュー '{0}' は {1} 等級のため、作成者・管理者のみ値を閲覧できます。",
   "ko": "피처 뷰 '{0}' 는 {1} 등급이라 만든 사람·관리자만 값을 볼 수 있습니다.",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ 는\\ (.+?)\\ 등급이라\\ 만든\\ 사람·관리자만\\ 값을\\ 볼\\ 수\\ 있습니다\\.$",
   "zh": "特征视图 '{0}' 为 {1} 等级,只有创建者和管理员可以查看其值。"
  },
  {
   "en": "Online publishing is turned off for feature view '{0}'.",
   "es": "La publicación en línea está desactivada para la vista de características '{0}'.",
   "ja": "フィーチャービュー '{0}' はオンライン公開がオフになっています。",
   "ko": "피처 뷰 '{0}' 는 온라인 게시가 꺼져 있습니다.",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ 는\\ 온라인\\ 게시가\\ 꺼져\\ 있습니다\\.$",
   "zh": "特征视图 '{0}' 的在线发布已关闭。"
  },
  {
   "en": "Feature view '{0}' was not found.",
   "es": "No se encontró la vista de características '{0}'.",
   "ja": "フィーチャービュー '{0}' が見つかりません。",
   "ko": "피처 뷰 '{0}' 를 찾을 수 없습니다.",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ 를\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到特征视图 '{0}'。"
  },
  {
   "en": "Feature view '{0}' has no feature '{1}'.",
   "es": "La vista de características '{0}' no tiene la característica '{1}'.",
   "ja": "フィーチャービュー '{0}' に '{1}' フィーチャーがありません。",
   "ko": "피처 뷰 '{0}' 에 '{1}' 피처가 없습니다.",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ 에\\ '(.+?)'\\ 피처가\\ 없습니다\\.$",
   "zh": "特征视图 '{0}' 中没有特征 '{1}'。"
  },
  {
   "en": "Feature view '{0}' has no successful materialization.",
   "es": "La vista de características '{0}' no tiene ninguna materialización exitosa.",
   "ja": "フィーチャービュー '{0}' に成功したマテリアライズがありません。",
   "ko": "피처 뷰 '{0}' 에 성공한 머티리얼라이즈가 없습니다.",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ 에\\ 성공한\\ 머티리얼라이즈가\\ 없습니다\\.$",
   "zh": "特征视图 '{0}' 没有成功的物化记录。"
  },
  {
   "en": "Features not in feature view '{0}': {1}",
   "es": "Características que no están en la vista de características '{0}': {1}",
   "ja": "フィーチャービュー '{0}' にないフィーチャー: {1}",
   "ko": "피처 뷰 '{0}' 에 없는 피처: {1}",
   "re": "^피처\\ 뷰\\ '(.+?)'\\ 에\\ 없는\\ 피처:\\ (.+?)$",
   "zh": "特征视图 '{0}' 中不存在的特征:{1}"
  },
  {
   "en": "The feature view ({1}) that feature service '{0}' points to does not exist.",
   "es": "No existe la vista de características ({1}) a la que apunta el servicio de características '{0}'.",
   "ja": "フィーチャーサービス '{0}' が指すフィーチャービュー({1})がありません。",
   "ko": "피처 서비스 '{0}' 가 가리키는 피처 뷰({1})가 없습니다.",
   "re": "^피처\\ 서비스\\ '(.+?)'\\ 가\\ 가리키는\\ 피처\\ 뷰\\((.+?)\\)가\\ 없습니다\\.$",
   "zh": "特征服务 '{0}' 所指向的特征视图({1})不存在。"
  },
  {
   "en": "Feature service '{0}' was not found.",
   "es": "No se encontró el servicio de características '{0}'.",
   "ja": "フィーチャーサービス '{0}' が見つかりません。",
   "ko": "피처 서비스 '{0}' 를 찾을 수 없습니다.",
   "re": "^피처\\ 서비스\\ '(.+?)'\\ 를\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到特征服务 '{0}'。"
  },
  {
   "en": "Feature service {0} v{1} · label {2}",
   "es": "Servicio de características {0} v{1} · etiqueta {2}",
   "ja": "フィーチャーサービス {0} v{1} · ラベル {2}",
   "ko": "피처 서비스 {0} v{1} · 라벨 {2}",
   "re": "^피처\\ 서비스\\ (.+?)\\ v(.+?)\\ ·\\ 라벨\\ (.+?)$",
   "zh": "特征服务 {0} v{1} · 标签 {2}"
  },
  {
   "en": "Cannot connect to the feature store: {0}",
   "es": "No se puede conectar con el almacén de características: {0}",
   "ja": "フィーチャーストアに接続できません: {0}",
   "ko": "피처 스토어에 연결할 수 없습니다: {0}",
   "re": "^피처\\ 스토어에\\ 연결할\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法连接到特征存储:{0}"
  },
  {
   "en": "The feature name '{0}' exists in both '{1}' and '{2}' — turn on the full name (view__feature) option.",
   "es": "El nombre de característica '{0}' existe tanto en '{1}' como en '{2}': active la opción de nombre completo (vista__característica).",
   "ja": "フィーチャー名 '{0}' が '{1}' と '{2}' の両方にあります — 完全名(ビュー__フィーチャー)オプションをオンにしてください。",
   "ko": "피처 이름 '{0}' 이 '{1}' 와 '{2}' 에 모두 있습니다 — 전체 이름(뷰__피처) 옵션을 켜세요.",
   "re": "^피처\\ 이름\\ '(.+?)'\\ 이\\ '(.+?)'\\ 와\\ '(.+?)'\\ 에\\ 모두\\ 있습니다\\ —\\ 전체\\ 이름\\(뷰__피처\\)\\ 옵션을\\ 켜세요\\.$",
   "zh": "特征名称 '{0}' 同时存在于 '{1}' 和 '{2}' 中 — 请开启完整名称(视图__特征)选项。"
  },
  {
   "en": "Feature lookup failed ({0})",
   "es": "Error al consultar la característica ({0})",
   "ja": "フィーチャーの取得に失敗しました({0})",
   "ko": "피처 조회 실패({0})",
   "re": "^피처\\ 조회\\ 실패\\((.+?)\\)$",
   "zh": "特征查询失败({0})"
  },
  {
   "en": "Required path argument is missing: {0}",
   "es": "Falta un argumento de ruta obligatorio: {0}",
   "ja": "必須のパス引数がありません: {0}",
   "ko": "필수 경로 인자가 없습니다: {0}",
   "re": "^필수\\ 경로\\ 인자가\\ 없습니다:\\ (.+?)$",
   "zh": "缺少必需的路径参数:{0}"
  },
  {
   "en": "Missing required terms: {0}",
   "es": "Faltan términos obligatorios: {0}",
   "ja": "必須語の欠落: {0}",
   "ko": "필수 포함어 누락: {0}",
   "re": "^필수\\ 포함어\\ 누락:\\ (.+?)$",
   "zh": "缺少必含词: {0}"
  },
  {
   "en": "The harness repository request failed: {0}",
   "es": "Error en la solicitud al repositorio del harness: {0}",
   "ja": "ハーネスリポジトリへのリクエストが失敗しました: {0}",
   "ko": "하네스 저장소 요청이 실패했습니다: {0}",
   "re": "^하네스\\ 저장소\\ 요청이\\ 실패했습니다:\\ (.+?)$",
   "zh": "Harness 仓库请求失败:{0}"
  },
  {
   "en": "Cannot create the harness repository: {0}",
   "es": "No se puede crear el repositorio del harness: {0}",
   "ja": "ハーネスリポジトリを作成できません: {0}",
   "ko": "하네스 저장소를 만들 수 없습니다: {0}",
   "re": "^하네스\\ 저장소를\\ 만들\\ 수\\ 없습니다:\\ (.+?)$",
   "zh": "无法创建 Harness 仓库:{0}"
  },
  {
   "en": "Harness file '{0}' does not exist.",
   "es": "El archivo del harness '{0}' no existe.",
   "ja": "ハーネスファイル '{0}' がありません。",
   "ko": "하네스 파일 '{0}' 이(가) 없습니다.",
   "re": "^하네스\\ 파일\\ '(.+?)'\\ 이\\(가\\)\\ 없습니다\\.$",
   "zh": "Harness 文件 '{0}' 不存在。"
  },
  {
   "en": "A harness file cannot exceed {0} characters.",
   "es": "Un archivo del harness no puede superar los {0} caracteres.",
   "ja": "ハーネスファイルは {0} 文字を超えられません。",
   "ko": "하네스 파일은 {0}자를 넘을 수 없습니다.",
   "re": "^하네스\\ 파일은\\ (.+?)자를\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "Harness 文件不能超过 {0} 个字符。"
  },
  {
   "en": "There can be at most {0} sub-agents.",
   "es": "Puede haber como máximo {0} subagentes.",
   "ja": "サブエージェントは最大 {0} 個です。",
   "ko": "하위 에이전트는 최대 {0}개입니다.",
   "re": "^하위\\ 에이전트는\\ 최대\\ (.+?)개입니다\\.$",
   "zh": "子智能体最多 {0} 个。"
  },
  {
   "en": "Model produced by training job '{0}' (training-service)",
   "es": "Modelo generado por el trabajo de entrenamiento '{0}' (training-service)",
   "ja": "学習ジョブ '{0}' の成果モデル (training-service)",
   "ko": "학습 잡 '{0}' 산출 모델 (training-service)",
   "re": "^학습\\ 잡\\ '(.+?)'\\ 산출\\ 모델\\ \\(training\\-service\\)$",
   "zh": "训练作业 '{0}' 产出的模型 (training-service)"
  },
  {
   "en": "Artifacts of training job '{0}' ({1})",
   "es": "Artefactos del trabajo de entrenamiento '{0}' ({1})",
   "ja": "学習ジョブ '{0}' の成果物({1})",
   "ko": "학습 잡 '{0}' 산출물 ({1})",
   "re": "^학습\\ 잡\\ '(.+?)'\\ 산출물\\ \\((.+?)\\)$",
   "zh": "训练作业 '{0}' 的产物({1})"
  },
  {
   "en": "Training job '{0}' was not found.",
   "es": "No se encontró el trabajo de entrenamiento '{0}'.",
   "ja": "学習ジョブ '{0}' が見つかりません。",
   "ko": "학습 잡 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^학습\\ 잡\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到训练作业 '{0}'。"
  },
  {
   "en": "Failed to submit the training job: {0}",
   "es": "Error al enviar el trabajo de entrenamiento: {0}",
   "ja": "学習ジョブの送信に失敗しました: {0}",
   "ko": "학습 잡 제출 실패: {0}",
   "re": "^학습\\ 잡\\ 제출\\ 실패:\\ (.+?)$",
   "zh": "提交训练作业失败:{0}"
  },
  {
   "en": "You can send up to {0} steps at a time.",
   "es": "Puede enviar hasta {0} pasos a la vez.",
   "ja": "一度に送信できるステップは {0} 個までです。",
   "ko": "한 번에 {0}개 단계까지 보낼 수 있습니다.",
   "re": "^한\\ 번에\\ (.+?)개\\ 단계까지\\ 보낼\\ 수\\ 있습니다\\.$",
   "zh": "一次最多可发送 {0} 个步骤。"
  },
  {
   "en": "You can select up to {0} at a time.",
   "es": "Puede seleccionar hasta {0} a la vez.",
   "ja": "一度に選択できるのは {0} 個までです。",
   "ko": "한 번에 {0}개까지 고를 수 있습니다.",
   "re": "^한\\ 번에\\ (.+?)개까지\\ 고를\\ 수\\ 있습니다\\.$",
   "zh": "一次最多可选择 {0} 个。"
  },
  {
   "en": "Up to {0} are issued at a time.",
   "es": "Se emiten hasta {0} a la vez.",
   "ja": "一度に発行するのは {0} 個までです。",
   "ko": "한 번에 {0}개까지 발급합니다.",
   "re": "^한\\ 번에\\ (.+?)개까지\\ 발급합니다\\.$",
   "zh": "一次最多签发 {0} 个。"
  },
  {
   "en": "You can upload up to {0} at a time.",
   "es": "Puede subir hasta {0} a la vez.",
   "ja": "一度にアップロードできるのは {0} 個までです。",
   "ko": "한 번에 {0}개까지 올릴 수 있습니다.",
   "re": "^한\\ 번에\\ (.+?)개까지\\ 올릴\\ 수\\ 있습니다\\.$",
   "zh": "一次最多可上传 {0} 个。"
  },
  {
   "en": "Up to {0} strings can be embedded at a time.",
   "es": "Se pueden incrustar (embedding) hasta {0} cadenas a la vez.",
   "ja": "一度に埋め込みできる文字列は {0} 個までです。",
   "ko": "한 번에 임베딩할 수 있는 문자열은 {0}개까지입니다.",
   "re": "^한\\ 번에\\ 임베딩할\\ 수\\ 있는\\ 문자열은\\ (.+?)개까지입니다\\.$",
   "zh": "一次最多可嵌入 {0} 个字符串。"
  },
  {
   "en": "No more than {0} API keys can be registered per serving.",
   "es": "No se pueden registrar más de {0} claves de API por servicio.",
   "ja": "1 つのサービングに登録できる API キーは {0} 件を超えられません。",
   "ko": "한 서빙에 등록할 API 키는 {0}건을 넘을 수 없습니다.",
   "re": "^한\\ 서빙에\\ 등록할\\ API\\ 키는\\ (.+?)건을\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "每个服务最多可注册 {0} 个 API 密钥。"
  },
  {
   "en": "No more than {0} models can be registered per serving.",
   "es": "No se pueden registrar más de {0} modelos por servicio.",
   "ja": "1 つのサービングに登録できるモデルは {0} 件を超えられません。",
   "ko": "한 서빙에 등록할 모델은 {0}건을 넘을 수 없습니다.",
   "re": "^한\\ 서빙에\\ 등록할\\ 모델은\\ (.+?)건을\\ 넘을\\ 수\\ 없습니다\\.$",
   "zh": "每个服务最多可注册 {0} 个模型。"
  },
  {
   "en": "An agent can have up to {0} keys in use — revoke keys you no longer use.",
   "es": "Un agente puede tener hasta {0} claves en uso: revoque las claves que ya no utilice.",
   "ja": "1 つのエージェントで使用中のキーは {0} 個までです — 使用していないキーを失効させてください。",
   "ko": "한 에이전트의 사용 중인 키는 {0}개까지입니다 — 쓰지 않는 키를 폐기하세요.",
   "re": "^한\\ 에이전트의\\ 사용\\ 중인\\ 키는\\ (.+?)개까지입니다\\ —\\ 쓰지\\ 않는\\ 키를\\ 폐기하세요\\.$",
   "zh": "每个智能体最多可同时使用 {0} 个密钥 — 请吊销不再使用的密钥。"
  },
  {
   "en": "Allocation type '{0}' was not found.",
   "es": "No se encontró el tipo de asignación '{0}'.",
   "ja": "割り当てタイプ '{0}' が見つかりません。",
   "ko": "할당 타입 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^할당\\ 타입\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到分配类型 '{0}'。"
  },
  {
   "en": "Up to {0} synthetic users at a time",
   "es": "Hasta {0} usuarios sintéticos a la vez",
   "ja": "合成ユーザーは一度に {0} 人まで",
   "ko": "합성사용자는 한 번에 {0}명까지",
   "re": "^합성사용자는\\ 한\\ 번에\\ (.+?)명까지$",
   "zh": "合成用户一次最多 {0} 名"
  },
  {
   "en": "Item '{0}' was not found.",
   "es": "No se encontró el elemento '{0}'.",
   "ja": "項目 '{0}' が見つかりません。",
   "ko": "항목 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^항목\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到项目 '{0}'。"
  },
  {
   "en": "A set can have up to {0} items.",
   "es": "Cada conjunto puede tener como máximo {0} elementos.",
   "ja": "項目は 1 セットあたり最大 {0} 個です。",
   "ko": "항목은 세트당 최대 {0}개입니다.",
   "re": "^항목은\\ 세트당\\ 최대\\ (.+?)개입니다\\.$",
   "zh": "每个集合最多 {0} 项。"
  },
  {
   "en": "The allowed domain must be in the form https://example.com: {0}",
   "es": "El dominio permitido debe tener el formato https://example.com: {0}",
   "ja": "許可ドメインは https://example.com の形式である必要があります: {0}",
   "ko": "허용 도메인은 https://example.com 형식이어야 합니다: {0}",
   "re": "^허용\\ 도메인은\\ https://example\\.com\\ 형식이어야\\ 합니다:\\ (.+?)$",
   "zh": "允许的域名必须采用 https://example.com 格式:{0}"
  },
  {
   "en": "The format of header '{0}' is invalid.",
   "es": "El formato del encabezado '{0}' no es válido.",
   "ja": "ヘッダー '{0}' の形式が正しくありません。",
   "ko": "헤더 '{0}' 형식이 올바르지 않습니다.",
   "re": "^헤더\\ '(.+?)'\\ 형식이\\ 올바르지\\ 않습니다\\.$",
   "zh": "标头 '{0}' 的格式无效。"
  },
  {
   "en": "The parentId of configuration node '{0}' is not in the list.",
   "es": "El parentId del nodo de configuración '{0}' no está en la lista.",
   "ja": "構成ノード '{0}' の parentId が一覧にありません。",
   "ko": "형상 노드 '{0}' 의 parentId 가 목록에 없습니다.",
   "re": "^형상\\ 노드\\ '(.+?)'\\ 의\\ parentId\\ 가\\ 목록에\\ 없습니다\\.$",
   "zh": "构型节点 '{0}' 的 parentId 不在列表中。"
  },
  {
   "en": "The configuration node id '{0}' is duplicated.",
   "es": "El id del nodo de configuración '{0}' está duplicado.",
   "ja": "構成ノード id '{0}' が重複しています。",
   "ko": "형상 노드 id '{0}' 가 중복되었습니다.",
   "re": "^형상\\ 노드\\ id\\ '(.+?)'\\ 가\\ 중복되었습니다\\.$",
   "zh": "构型节点 id '{0}' 重复。"
  },
  {
   "en": "Call record '{0}' was not found.",
   "es": "No se encontró el registro de llamada '{0}'.",
   "ja": "呼び出し履歴 '{0}' が見つかりません。",
   "ko": "호출 기록 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^호출\\ 기록\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到调用记录 '{0}'。"
  },
  {
   "en": "Call failed: {0}",
   "es": "Error en la llamada: {0}",
   "ja": "呼び出しに失敗しました: {0}",
   "ko": "호출 실패: {0}",
   "re": "^호출\\ 실패:\\ (.+?)$",
   "zh": "调用失败:{0}"
  },
  {
   "en": "Call failed: {0}",
   "es": "No se pudo llamar: {0}",
   "ja": "呼び出せませんでした: {0}",
   "ko": "호출하지 못했습니다: {0}",
   "re": "^호출하지\\ 못했습니다:\\ (.+?)$",
   "zh": "调用失败: {0}"
  },
  {
   "en": "The extension must be one of {0}.",
   "es": "La extensión debe ser una de {0}.",
   "ja": "拡張子は {0} のいずれかである必要があります。",
   "ko": "확장자는 {0} 중 하나여야 합니다.",
   "re": "^확장자는\\ (.+?)\\ 중\\ 하나여야\\ 합니다\\.$",
   "zh": "扩展名必须是 {0} 之一。"
  },
  {
   "en": "Environment variable '{0}' already exists.",
   "es": "La variable de entorno '{0}' ya existe.",
   "ja": "環境変数 '{0}' はすでに存在します。",
   "ko": "환경 변수 '{0}' 은(는) 이미 있습니다.",
   "re": "^환경\\ 변수\\ '(.+?)'\\ 은\\(는\\)\\ 이미\\ 있습니다\\.$",
   "zh": "环境变量 '{0}' 已存在。"
  },
  {
   "en": "Environment variable '{0}' was not found.",
   "es": "No se encontró la variable de entorno '{0}'.",
   "ja": "環境変数 '{0}' が見つかりません。",
   "ko": "환경 변수 '{0}' 을(를) 찾을 수 없습니다.",
   "re": "^환경\\ 변수\\ '(.+?)'\\ 을\\(를\\)\\ 찾을\\ 수\\ 없습니다\\.$",
   "zh": "未找到环境变量 '{0}'。"
  },
  {
   "en": "Environment variable '{0}' is duplicated.",
   "es": "La variable de entorno '{0}' está duplicada.",
   "ja": "環境変数 '{0}' が重複しています。",
   "ko": "환경 변수 '{0}' 이 중복됐습니다.",
   "re": "^환경\\ 변수\\ '(.+?)'\\ 이\\ 중복됐습니다\\.$",
   "zh": "环境变量 '{0}' 重复。"
  },
  {
   "en": "The environment variable name '{0}' may contain only letters, digits, and underscores, and cannot start with a digit.",
   "es": "El nombre de variable de entorno '{0}' solo puede contener letras, dígitos y guiones bajos, y no puede empezar por un dígito.",
   "ja": "環境変数名 '{0}' には英字・数字・アンダースコアのみ使用でき、数字で始めることはできません。",
   "ko": "환경 변수 이름 '{0}' 은(는) 영문자·숫자·밑줄만 쓸 수 있고 숫자로 시작할 수 없습니다.",
   "re": "^환경\\ 변수\\ 이름\\ '(.+?)'\\ 은\\(는\\)\\ 영문자·숫자·밑줄만\\ 쓸\\ 수\\ 있고\\ 숫자로\\ 시작할\\ 수\\ 없습니다\\.$",
   "zh": "环境变量名 '{0}' 只能包含字母、数字和下划线,且不能以数字开头。"
  },
  {
   "en": "Failed to delete environment resources: {0}",
   "es": "No se pudieron eliminar los recursos del entorno: {0}",
   "ja": "環境リソースを削除できませんでした: {0}",
   "ko": "환경 자원을 지우지 못했습니다: {0}",
   "re": "^환경\\ 자원을\\ 지우지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法删除环境资源:{0}"
  },
  {
   "en": "Failed to stop the environment: {0}",
   "es": "No se pudo detener el entorno: {0}",
   "ja": "環境を停止できませんでした: {0}",
   "ko": "환경을 멈추지 못했습니다: {0}",
   "re": "^환경을\\ 멈추지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法停止环境:{0}"
  },
  {
   "en": "Failed to start the environment: {0}",
   "es": "No se pudo iniciar el entorno: {0}",
   "ja": "環境を開始できませんでした: {0}",
   "ko": "환경을 시작하지 못했습니다: {0}",
   "re": "^환경을\\ 시작하지\\ 못했습니다:\\ (.+?)$",
   "zh": "无法启动环境:{0}"
  },
  {
   "en": "Each user can have up to {0} active API keys. Revoke keys you no longer use.",
   "es": "Cada usuario puede tener hasta {0} claves de API activas. Revoque las claves que ya no utilice.",
   "ja": "有効な API キーは 1 ユーザーあたり {0} 個までです。使用していないキーを失効させてください。",
   "ko": "활성 API 키는 사용자당 {0}개까지입니다. 쓰지 않는 키를 폐기하세요.",
   "re": "^활성\\ API\\ 키는\\ 사용자당\\ (.+?)개까지입니다\\.\\ 쓰지\\ 않는\\ 키를\\ 폐기하세요\\.$",
   "zh": "每位用户最多可有 {0} 个有效 API 密钥。请吊销不再使用的密钥。"
  },
  {
   "en": "The actual value of a regression task must be a number: {0}",
   "es": "El valor real de una tarea de regresión debe ser un número: {0}",
   "ja": "回帰タスクの実測値は数値である必要があります: {0}",
   "ko": "회귀 과제의 실제값은 숫자여야 합니다: {0}",
   "re": "^회귀\\ 과제의\\ 실제값은\\ 숫자여야\\ 합니다:\\ (.+?)$",
   "zh": "回归任务的实际值必须是数字:{0}"
  },
  {
   "en": "Cannot create an approval request because sign-up approval line '{0}' has no steps.",
   "es": "No se puede crear la solicitud de aprobación porque la línea de aprobación de registro '{0}' no tiene pasos.",
   "ja": "会員登録の承認ライン '{0}' にステップがないため、承認依頼を作成できません。",
   "ko": "회원 가입 결재선 '{0}' 에 단계가 없어 결재 요청을 만들 수 없습니다.",
   "re": "^회원\\ 가입\\ 결재선\\ '(.+?)'\\ 에\\ 단계가\\ 없어\\ 결재\\ 요청을\\ 만들\\ 수\\ 없습니다\\.$",
   "zh": "注册审批流程 '{0}' 没有步骤,无法创建审批请求。"
  },
  {
   "en": "Cannot process the sign-up request because sign-up approval line '{0}' does not exist.",
   "es": "No se puede procesar la solicitud de registro porque la línea de aprobación de registro '{0}' no existe.",
   "ja": "会員登録の承認ライン '{0}' がないため、登録申請を処理できません。",
   "ko": "회원 가입 결재선 '{0}' 이(가) 없어 가입 신청을 처리할 수 없습니다.",
   "re": "^회원\\ 가입\\ 결재선\\ '(.+?)'\\ 이\\(가\\)\\ 없어\\ 가입\\ 신청을\\ 처리할\\ 수\\ 없습니다\\.$",
   "zh": "注册审批流程 '{0}' 不存在,无法处理注册申请。"
  }
 ],
 "terms": {
  "CA 인증서": {
   "en": "CA certificate",
   "es": "Certificado de CA",
   "ja": "CA 証明書",
   "zh": "CA 证书"
  },
  "CI 파이프라인 수정": {
   "en": "Editing the CI pipeline",
   "es": "Editar el pipeline de CI",
   "ja": "CI パイプラインの変更",
   "zh": "修改 CI 流水线"
  },
  "DAG 생성": {
   "en": "DAG generation",
   "es": "Generación del DAG",
   "ja": "DAG 生成",
   "zh": "DAG 生成"
  },
  "Deployment 생성": {
   "en": "Creating the Deployment",
   "es": "Crear el Deployment",
   "ja": "Deployment の作成",
   "zh": "创建 Deployment"
  },
  "Gitea 반영": {
   "en": "Gitea sync",
   "es": "Sincronización con Gitea",
   "ja": "Gitea 反映",
   "zh": "同步到 Gitea"
  },
  "Pull Request 병합": {
   "en": "Merging a Pull Request",
   "es": "Fusionar una Pull Request",
   "ja": "Pull Request のマージ",
   "zh": "合并 Pull Request"
  },
  "Pull Request 생성": {
   "en": "Creating a Pull Request",
   "es": "Crear una Pull Request",
   "ja": "Pull Request の作成",
   "zh": "创建 Pull Request"
  },
  "Pull Request 코멘트": {
   "en": "Commenting on a Pull Request",
   "es": "Comentar en una Pull Request",
   "ja": "Pull Request へのコメント",
   "zh": "评论 Pull Request"
  },
  "Role 배정(roleIds) 변경": {
   "en": "Changing Role assignment (roleIds)",
   "es": "Cambiar la asignación de Role (roleIds)",
   "ja": "Role 割り当て(roleIds)の変更",
   "zh": "更改 Role 分配(roleIds)"
  },
  "SSO 로그인": {
   "en": "SSO login",
   "es": "Inicio de sesión SSO",
   "ja": "SSO ログイン",
   "zh": "SSO 登录"
  },
  "dev 이외 환경 배포": {
   "en": "Deploying to environments other than dev",
   "es": "Desplegar en entornos distintos de dev",
   "ja": "dev 以外の環境へのデプロイ",
   "zh": "部署到 dev 以外的环境"
  },
  "taskDatasets 의 datasetId": {
   "en": "datasetId of taskDatasets",
   "es": "datasetId de taskDatasets",
   "ja": "taskDatasets の datasetId",
   "zh": "taskDatasets 的 datasetId"
  },
  "taskDatasets 의 task": {
   "en": "task of taskDatasets",
   "es": "task de taskDatasets",
   "ja": "taskDatasets の task",
   "zh": "taskDatasets 的 task"
  },
  "taskDatasets 의 키": {
   "en": "Keys of taskDatasets",
   "es": "Claves de taskDatasets",
   "ja": "taskDatasets のキー",
   "zh": "taskDatasets 的键"
  },
  "taskNames 의 각 항목": {
   "en": "Each item of taskNames",
   "es": "Cada elemento de taskNames",
   "ja": "taskNames の各項目",
   "zh": "taskNames 的每一项"
  },
  "tasks 의 각 항목": {
   "en": "Each item of tasks",
   "es": "Cada elemento de tasks",
   "ja": "tasks の各項目",
   "zh": "tasks 的每一项"
  },
  "가입 상태(status) 변경": {
   "en": "Changing sign-up status (status)",
   "es": "Cambiar el estado de registro (status)",
   "ja": "登録状態(status)の変更",
   "zh": "更改注册状态(status)"
  },
  "가입 승인 대기 사용자": {
   "en": "Users awaiting sign-up approval",
   "es": "Usuarios pendientes de aprobación de registro",
   "ja": "登録承認待ちのユーザー",
   "zh": "等待注册审批的用户"
  },
  "가입 확인": {
   "en": "Sign-up confirmation",
   "es": "Confirmación de registro",
   "ja": "登録確認",
   "zh": "注册确认"
  },
  "개발 템플릿 등록": {
   "en": "Registering a dev template",
   "es": "Registrar una plantilla de desarrollo",
   "ja": "開発テンプレートの登録",
   "zh": "注册开发模板"
  },
  "개발 템플릿 삭제": {
   "en": "Deleting a dev template",
   "es": "Eliminar una plantilla de desarrollo",
   "ja": "開発テンプレートの削除",
   "zh": "删除开发模板"
  },
  "개발 템플릿 수정": {
   "en": "Editing a dev template",
   "es": "Editar una plantilla de desarrollo",
   "ja": "開発テンプレートの変更",
   "zh": "修改开发模板"
  },
  "개발환경 삭제": {
   "en": "Deleting a Dev Environment",
   "es": "Eliminar un Dev Environment",
   "ja": "開発環境の削除",
   "zh": "删除开发环境"
  },
  "개발환경 설정 수정": {
   "en": "Editing Dev Environment settings",
   "es": "Editar la configuración del Dev Environment",
   "ja": "開発環境設定の変更",
   "zh": "修改开发环境设置"
  },
  "결재": {
   "en": "Approval",
   "es": "Aprobación",
   "ja": "承認",
   "zh": "审批"
  },
  "결재 상신": {
   "en": "Submitting for approval",
   "es": "Enviar para aprobación",
   "ja": "承認申請",
   "zh": "提交审批"
  },
  "결재 요청 생성": {
   "en": "Creating an approval request",
   "es": "Crear una solicitud de aprobación",
   "ja": "承認依頼の作成",
   "zh": "创建审批请求"
  },
  "결재 요청 제출": {
   "en": "Submitting an approval request",
   "es": "Enviar una solicitud de aprobación",
   "ja": "承認依頼の提出",
   "zh": "提交审批请求"
  },
  "결재선 단계를 교체": {
   "en": "Replacing approval line steps",
   "es": "Reemplazar los pasos de la línea de aprobación",
   "ja": "承認ラインの段階の置き換え",
   "zh": "替换审批流程步骤"
  },
  "구성 저장": {
   "en": "Saving the configuration",
   "es": "Guardar la configuración",
   "ja": "構成の保存",
   "zh": "保存配置"
  },
  "내부 서빙 기동 중": {
   "en": "Internal serving starting up",
   "es": "Serving interno iniciándose",
   "ja": "内部サービング起動中",
   "zh": "内部服务启动中"
  },
  "다른 사용자 정보 변경": {
   "en": "Changing another user's information",
   "es": "Cambiar la información de otro usuario",
   "ja": "他のユーザー情報の変更",
   "zh": "更改其他用户信息"
  },
  "다른 사용자의 소속 그룹 조회": {
   "en": "Viewing another user's groups",
   "es": "Consultar los grupos de otro usuario",
   "ja": "他のユーザーの所属グループの照会",
   "zh": "查询其他用户所属组"
  },
  "단가 등록": {
   "en": "Registering a unit price",
   "es": "Registrar un precio unitario",
   "ja": "単価の登録",
   "zh": "登记单价"
  },
  "단가 변경": {
   "en": "Changing a unit price",
   "es": "Cambiar un precio unitario",
   "ja": "単価の変更",
   "zh": "更改单价"
  },
  "단가 삭제": {
   "en": "Deleting a unit price",
   "es": "Eliminar un precio unitario",
   "ja": "単価の削除",
   "zh": "删除单价"
  },
  "단계 조회": {
   "en": "Step lookup",
   "es": "Consulta de pasos",
   "ja": "ステップ照会",
   "zh": "步骤查询"
  },
  "대화": {
   "en": "Conversation",
   "es": "Conversación",
   "ja": "会話",
   "zh": "对话"
  },
  "데모 시드": {
   "en": "Demo seed",
   "es": "Semilla de demostración",
   "ja": "デモシード",
   "zh": "演示种子数据"
  },
  "데이터셋 요청": {
   "en": "Dataset request",
   "es": "Solicitud de conjunto de datos",
   "ja": "データセット要求",
   "zh": "数据集请求"
  },
  "데이터셋 조회": {
   "en": "Dataset lookup",
   "es": "Consulta de conjunto de datos",
   "ja": "データセット照会",
   "zh": "数据集查询"
  },
  "런타임 환경 변수 삭제": {
   "en": "Deleting a runtime environment variable",
   "es": "Eliminar una variable de entorno del runtime",
   "ja": "ランタイム環境変数の削除",
   "zh": "删除运行时环境变量"
  },
  "런타임 환경 변수 수정": {
   "en": "Editing a runtime environment variable",
   "es": "Editar una variable de entorno del runtime",
   "ja": "ランタイム環境変数の変更",
   "zh": "修改运行时环境变量"
  },
  "런타임 환경 변수 추가": {
   "en": "Adding a runtime environment variable",
   "es": "Añadir una variable de entorno del runtime",
   "ja": "ランタイム環境変数の追加",
   "zh": "添加运行时环境变量"
  },
  "롤아웃을 시작": {
   "en": "Starting the rollout",
   "es": "Iniciar el despliegue progresivo",
   "ja": "ロールアウトの開始",
   "zh": "开始发布"
  },
  "멤버 초대": {
   "en": "Inviting members",
   "es": "Invitar miembros",
   "ja": "メンバーの招待",
   "zh": "邀请成员"
  },
  "모델": {
   "en": "Model",
   "es": "Modelo",
   "ja": "モデル",
   "zh": "模型"
  },
  "반영하지 못한 정의 되돌림": {
   "en": "Reverting definitions that were not applied",
   "es": "Revertir las definiciones no aplicadas",
   "ja": "反映できなかった定義の取り消し",
   "zh": "回滚未能生效的定义"
  },
  "배포": {
   "en": "Deployment",
   "es": "Despliegue",
   "ja": "デプロイ",
   "zh": "部署"
  },
  "배포 되돌리기": {
   "en": "Rolling back a deployment",
   "es": "Revertir un despliegue",
   "ja": "デプロイのロールバック",
   "zh": "回滚部署"
  },
  "버전 목록": {
   "en": "Version list",
   "es": "Lista de versiones",
   "ja": "バージョン一覧",
   "zh": "版本列表"
  },
  "버전 조회": {
   "en": "Version lookup",
   "es": "Consulta de versión",
   "ja": "バージョン照会",
   "zh": "版本查询"
  },
  "벤치마크": {
   "en": "Benchmark",
   "es": "Benchmark",
   "ja": "ベンチマーク",
   "zh": "基准测试"
  },
  "보안 패치": {
   "en": "Security patch",
   "es": "Parche de seguridad",
   "ja": "セキュリティパッチ",
   "zh": "安全补丁"
  },
  "보안 패치 병합": {
   "en": "Merging a security patch",
   "es": "Fusionar un parche de seguridad",
   "ja": "セキュリティパッチのマージ",
   "zh": "合并安全补丁"
  },
  "볼륨 설정 변경": {
   "en": "Changing volume settings",
   "es": "Cambiar la configuración del volumen",
   "ja": "ボリューム設定の変更",
   "zh": "更改卷设置"
  },
  "볼륨 연결": {
   "en": "Attaching a volume",
   "es": "Conectar un volumen",
   "ja": "ボリュームの接続",
   "zh": "挂载卷"
  },
  "볼륨 연결 해제": {
   "en": "Detaching a volume",
   "es": "Desconectar un volumen",
   "ja": "ボリュームの接続解除",
   "zh": "卸载卷"
  },
  "비밀번호 재설정": {
   "en": "Password reset",
   "es": "Restablecimiento de contraseña",
   "ja": "パスワードリセット",
   "zh": "重置密码"
  },
  "비용 없음": {
   "en": "No cost",
   "es": "Sin coste",
   "ja": "費用なし",
   "zh": "无费用"
  },
  "빌드": {
   "en": "Build",
   "es": "Compilación",
   "ja": "ビルド",
   "zh": "构建"
  },
  "빌드 실행": {
   "en": "Running a build",
   "es": "Ejecutar una compilación",
   "ja": "ビルドの実行",
   "zh": "运行构建"
  },
  "빌드 전 맞추기": {
   "en": "Pre-build sync",
   "es": "Sincronización previa a la compilación",
   "ja": "ビルド前の同期",
   "zh": "构建前同步"
  },
  "사용자 권한 설정": {
   "en": "User permission settings",
   "es": "Configuración de permisos de usuario",
   "ja": "ユーザー権限設定",
   "zh": "用户权限设置"
  },
  "사용자 그룹 구성원 변경": {
   "en": "Changing user group members",
   "es": "Cambiar los miembros de un grupo de usuarios",
   "ja": "ユーザーグループのメンバー変更",
   "zh": "更改用户组成员"
  },
  "사용자 그룹 등록": {
   "en": "Registering a user group",
   "es": "Registrar un grupo de usuarios",
   "ja": "ユーザーグループの登録",
   "zh": "注册用户组"
  },
  "사용자 그룹 변경": {
   "en": "Changing a user group",
   "es": "Cambiar un grupo de usuarios",
   "ja": "ユーザーグループの変更",
   "zh": "更改用户组"
  },
  "사용자 그룹 삭제": {
   "en": "Deleting a user group",
   "es": "Eliminar un grupo de usuarios",
   "ja": "ユーザーグループの削除",
   "zh": "删除用户组"
  },
  "사용자 그룹 조회": {
   "en": "Viewing user groups",
   "es": "Consultar grupos de usuarios",
   "ja": "ユーザーグループの照会",
   "zh": "查询用户组"
  },
  "사용자 등록": {
   "en": "Registering a user",
   "es": "Registrar un usuario",
   "ja": "ユーザーの登録",
   "zh": "注册用户"
  },
  "사용자 목록 조회": {
   "en": "User list lookup",
   "es": "Consulta de la lista de usuarios",
   "ja": "ユーザー一覧の照会",
   "zh": "查询用户列表"
  },
  "사용자 삭제": {
   "en": "Deleting a user",
   "es": "Eliminar un usuario",
   "ja": "ユーザーの削除",
   "zh": "删除用户"
  },
  "사용자 템플릿 동기화": {
   "en": "Syncing a user template",
   "es": "Sincronizar una plantilla de usuario",
   "ja": "ユーザーテンプレートの同期",
   "zh": "同步用户模板"
  },
  "사용자 템플릿 생성": {
   "en": "Creating a user template",
   "es": "Crear una plantilla de usuario",
   "ja": "ユーザーテンプレートの作成",
   "zh": "创建用户模板"
  },
  "사용자가 외부 LLM 으로 전환": {
   "en": "User switched to an external LLM",
   "es": "El usuario cambió a un LLM externo",
   "ja": "ユーザーが外部 LLM に切り替え",
   "zh": "用户切换到外部 LLM"
  },
  "삭제": {
   "en": "Deletion",
   "es": "Eliminación",
   "ja": "削除",
   "zh": "删除"
  },
  "서빙": {
   "en": "Serving",
   "es": "Serving",
   "ja": "サービング",
   "zh": "服务"
  },
  "서울특별시 용산구 한강대로 (데모)": {
   "en": "Hangang-daero, Yongsan-gu, Seoul (demo)",
   "es": "Hangang-daero, Yongsan-gu, Seúl (demo)",
   "ja": "ソウル特別市 龍山区 漢江大路(デモ)",
   "zh": "首尔特别市 龙山区 汉江大路(演示)"
  },
  "소스 저장소 맞추기(백필)": {
   "en": "Source repository sync (backfill)",
   "es": "Sincronización del repositorio de código (relleno)",
   "ja": "ソースリポジトリの同期(バックフィル)",
   "zh": "源码仓库同步(回填)"
  },
  "수정": {
   "en": "Modification",
   "es": "Modificación",
   "ja": "変更",
   "zh": "修改"
  },
  "수집 기록 조회": {
   "en": "Collection history lookup",
   "es": "Consulta del historial de recopilación",
   "ja": "収集履歴の照会",
   "zh": "查询采集记录"
  },
  "스크립트 조회": {
   "en": "Script lookup",
   "es": "Consulta de scripts",
   "ja": "スクリプト照会",
   "zh": "脚本查询"
  },
  "시작": {
   "en": "Start",
   "es": "Iniciar",
   "ja": "開始",
   "zh": "启动"
  },
  "신청서 저장": {
   "en": "Saving the application form",
   "es": "Guardar el formulario de solicitud",
   "ja": "申請書の保存",
   "zh": "保存申请单"
  },
  "실행 · 종료": {
   "en": "Run · stop",
   "es": "Ejecutar · detener",
   "ja": "実行 · 終了",
   "zh": "运行 · 停止"
  },
  "실행 시작": {
   "en": "Starting a run",
   "es": "Inicio de la ejecución",
   "ja": "実行開始",
   "zh": "开始运行"
  },
  "알림 규칙 삭제": {
   "en": "Deleting an alert rule",
   "es": "Eliminar una regla de alerta",
   "ja": "通知ルールの削除",
   "zh": "删除告警规则"
  },
  "알림 규칙 수정": {
   "en": "Editing an alert rule",
   "es": "Editar una regla de alerta",
   "ja": "通知ルールの変更",
   "zh": "修改告警规则"
  },
  "알림 규칙 추가": {
   "en": "Adding an alert rule",
   "es": "Añadir una regla de alerta",
   "ja": "通知ルールの追加",
   "zh": "添加告警规则"
  },
  "알림 규칙 테스트": {
   "en": "Testing an alert rule",
   "es": "Probar una regla de alerta",
   "ja": "通知ルールのテスト",
   "zh": "测试告警规则"
  },
  "에이전트 생성": {
   "en": "Creating an agent",
   "es": "Crear un agente",
   "ja": "エージェントの作成",
   "zh": "创建智能体"
  },
  "에이전트 실행 토큰 거두기": {
   "en": "Revoking an agent run token",
   "es": "Revocar un token de ejecución del agente",
   "ja": "エージェント実行トークンの取り消し",
   "zh": "撤销智能体运行令牌"
  },
  "에이전트 실행에 저장소를 쓰기": {
   "en": "Using the repository for agent runs",
   "es": "Usar el repositorio para ejecuciones del agente",
   "ja": "エージェント実行へのリポジトリの使用",
   "zh": "将仓库用于智能体运行"
  },
  "엔티티": {
   "en": "Entity",
   "es": "Entidad",
   "ja": "エンティティ",
   "zh": "实体"
  },
  "옛 리소스 정리": {
   "en": "Cleaning up old resources",
   "es": "Limpieza de recursos antiguos",
   "ja": "古いリソースの整理",
   "zh": "清理旧资源"
  },
  "외부 모델 정보를 바꿀": {
   "en": "Changing external model information",
   "es": "Cambiar la información del modelo externo",
   "ja": "外部モデル情報の変更",
   "zh": "更改外部模型信息"
  },
  "워크스페이스 도구 팩": {
   "en": "Workspace tool pack",
   "es": "Paquete de herramientas del workspace",
   "ja": "ワークスペースツールパック",
   "zh": "工作区工具包"
  },
  "워크스페이스 생성": {
   "en": "Creating a workspace",
   "es": "Crear un workspace",
   "ja": "ワークスペースの作成",
   "zh": "创建工作区"
  },
  "워크스페이스 시작": {
   "en": "Starting a workspace",
   "es": "Iniciar un workspace",
   "ja": "ワークスペースの開始",
   "zh": "启动工作区"
  },
  "워크스페이스 중지": {
   "en": "Stopping a workspace",
   "es": "Detener un workspace",
   "ja": "ワークスペースの停止",
   "zh": "停止工作区"
  },
  "워크스페이스 초기화": {
   "en": "Resetting a workspace",
   "es": "Restablecer un workspace",
   "ja": "ワークスペースの初期化",
   "zh": "重置工作区"
  },
  "워크스페이스 포트 삭제": {
   "en": "Deleting a workspace port",
   "es": "Eliminar un puerto del workspace",
   "ja": "ワークスペースポートの削除",
   "zh": "删除工作区端口"
  },
  "워크스페이스 포트 연결": {
   "en": "Connecting a workspace port",
   "es": "Conectar un puerto del workspace",
   "ja": "ワークスペースポートの接続",
   "zh": "连接工作区端口"
  },
  "워크스페이스에 받기": {
   "en": "Pulling into a workspace",
   "es": "Descargar en el workspace",
   "ja": "ワークスペースへの取り込み",
   "zh": "拉取到工作区"
  },
  "원천 파일 다운로드 URL": {
   "en": "Source file download URL",
   "es": "URL de descarga del archivo de origen",
   "ja": "元ファイルのダウンロード URL",
   "zh": "源文件下载 URL"
  },
  "월 마감": {
   "en": "Monthly closing",
   "es": "Cierre mensual",
   "ja": "月次締め",
   "zh": "月结"
  },
  "월 마감 취소": {
   "en": "Cancelling monthly closing",
   "es": "Cancelar el cierre mensual",
   "ja": "月次締めの取り消し",
   "zh": "取消月结"
  },
  "이 도구 카탈로그": {
   "en": "This tool catalog",
   "es": "Este catálogo de herramientas",
   "ja": "このツールカタログ",
   "zh": "此工具目录"
  },
  "이 모델": {
   "en": "This model",
   "es": "Este modelo",
   "ja": "このモデル",
   "zh": "此模型"
  },
  "이 벤치마크": {
   "en": "This benchmark",
   "es": "Este benchmark",
   "ja": "このベンチマーク",
   "zh": "此基准测试"
  },
  "이 샌드박스": {
   "en": "This sandbox",
   "es": "Este sandbox",
   "ja": "このサンドボックス",
   "zh": "此沙箱"
  },
  "이 서빙": {
   "en": "This serving",
   "es": "Este serving",
   "ja": "このサービング",
   "zh": "此服务"
  },
  "이 스크립트": {
   "en": "This script",
   "es": "Este script",
   "ja": "このスクリプト",
   "zh": "此脚本"
  },
  "이 실험": {
   "en": "This experiment",
   "es": "Este experimento",
   "ja": "この実験",
   "zh": "此实验"
  },
  "이 에이전트": {
   "en": "This agent",
   "es": "Este agente",
   "ja": "このエージェント",
   "zh": "此智能体"
  },
  "이 워크플로우": {
   "en": "This workflow",
   "es": "Este flujo de trabajo",
   "ja": "このワークフロー",
   "zh": "此工作流"
  },
  "이 작업": {
   "en": "This task",
   "es": "Esta tarea",
   "ja": "この作業",
   "zh": "此任务"
  },
  "이 지식 베이스": {
   "en": "This knowledge base",
   "es": "Esta base de conocimiento",
   "ja": "このナレッジベース",
   "zh": "此知识库"
  },
  "이 플랫폼에서 실행": {
   "en": "Running on this platform",
   "es": "Ejecutar en esta plataforma",
   "ja": "このプラットフォームで実行",
   "zh": "在本平台上运行"
  },
  "이 플레이그라운드": {
   "en": "This playground",
   "es": "Este playground",
   "ja": "このプレイグラウンド",
   "zh": "此试验场"
  },
  "이 항목": {
   "en": "This item",
   "es": "Este elemento",
   "ja": "この項目",
   "zh": "此项"
  },
  "이메일 변경": {
   "en": "Changing email",
   "es": "Cambiar el correo electrónico",
   "ja": "メールアドレスの変更",
   "zh": "更改邮箱"
  },
  "이미지 보안 스캔 요청": {
   "en": "Requesting an image security scan",
   "es": "Solicitar un análisis de seguridad de imagen",
   "ja": "イメージセキュリティスキャンの依頼",
   "zh": "请求镜像安全扫描"
  },
  "자동 마감(정산 기일)": {
   "en": "Automatic closing (settlement date)",
   "es": "Cierre automático (fecha de liquidación)",
   "ja": "自動締め(精算期日)",
   "zh": "自动结账(结算日)"
  },
  "자동 보안 패치 설정": {
   "en": "Configuring automatic security patches",
   "es": "Configurar parches de seguridad automáticos",
   "ja": "自動セキュリティパッチの設定",
   "zh": "配置自动安全补丁"
  },
  "재계산": {
   "en": "Recalculation",
   "es": "Recálculo",
   "ja": "再計算",
   "zh": "重新计算"
  },
  "재실행": {
   "en": "Rerun",
   "es": "Volver a ejecutar",
   "ja": "再実行",
   "zh": "重新运行"
  },
  "재파싱 요청": {
   "en": "Re-parse request",
   "es": "Solicitud de reanálisis",
   "ja": "再パース要求",
   "zh": "重新解析请求"
  },
  "저장소 파일 수정": {
   "en": "Editing repository files",
   "es": "Editar archivos del repositorio",
   "ja": "リポジトリファイルの変更",
   "zh": "修改仓库文件"
  },
  "정산 설정": {
   "en": "Settlement settings",
   "es": "Configuración de liquidación",
   "ja": "精算設定",
   "zh": "结算设置"
  },
  "정산서 발송": {
   "en": "Sending the statement",
   "es": "Envío del estado de cuenta",
   "ja": "精算書の送付",
   "zh": "发送结算单"
  },
  "제출": {
   "en": "Submission",
   "es": "Envío",
   "ja": "提出",
   "zh": "提交"
  },
  "준비 완료": {
   "en": "Ready",
   "es": "Listo",
   "ja": "準備完了",
   "zh": "就绪"
  },
  "중지": {
   "en": "Stop",
   "es": "Detener",
   "ja": "停止",
   "zh": "停止"
  },
  "즉시 수집": {
   "en": "Immediate collection",
   "es": "Recopilación inmediata",
   "ja": "即時収集",
   "zh": "立即采集"
  },
  "철근콘크리트(RC) 주차장": {
   "en": "Reinforced concrete (RC) parking garage",
   "es": "Aparcamiento de hormigón armado (RC)",
   "ja": "鉄筋コンクリート(RC)駐車場",
   "zh": "钢筋混凝土(RC)停车场"
  },
  "초대": {
   "en": "Invitation",
   "es": "Invitación",
   "ja": "招待",
   "zh": "邀请"
  },
  "취소": {
   "en": "Cancellation",
   "es": "Cancelación",
   "ja": "キャンセル",
   "zh": "取消"
  },
  "클라이언트 인증서": {
   "en": "Client certificate",
   "es": "Certificado de cliente",
   "ja": "クライアント証明書",
   "zh": "客户端证书"
  },
  "클라이언트 키": {
   "en": "Client key",
   "es": "Clave de cliente",
   "ja": "クライアントキー",
   "zh": "客户端密钥"
  },
  "템플릿 소스 저장소 동기화": {
   "en": "Syncing the template source repository",
   "es": "Sincronizar el repositorio de código de la plantilla",
   "ja": "テンプレートソースリポジトリの同期",
   "zh": "同步模板源码仓库"
  },
  "템플릿 소스 저장소 브랜치 삭제": {
   "en": "Deleting a template source repository branch",
   "es": "Eliminar una rama del repositorio de código de la plantilla",
   "ja": "テンプレートソースリポジトリのブランチ削除",
   "zh": "删除模板源码仓库分支"
  },
  "템플릿 소스 저장소 브랜치 생성": {
   "en": "Creating a template source repository branch",
   "es": "Crear una rama en el repositorio de código de la plantilla",
   "ja": "テンプレートソースリポジトリのブランチ作成",
   "zh": "创建模板源码仓库分支"
  },
  "템플릿 소스 저장소 파일 삭제": {
   "en": "Deleting a template source repository file",
   "es": "Eliminar un archivo del repositorio de código de la plantilla",
   "ja": "テンプレートソースリポジトリのファイル削除",
   "zh": "删除模板源码仓库文件"
  },
  "템플릿 소스 저장소 파일 추가": {
   "en": "Adding a template source repository file",
   "es": "Añadir un archivo al repositorio de código de la plantilla",
   "ja": "テンプレートソースリポジトリのファイル追加",
   "zh": "添加模板源码仓库文件"
  },
  "팩 에이전트 도구": {
   "en": "Pack agent tools",
   "es": "Herramientas de agente del paquete",
   "ja": "パックのエージェントツール",
   "zh": "包智能体工具"
  },
  "플랫폼에 없는 사용자(자동 생성 꺼짐)": {
   "en": "Users not on the platform (auto-creation off)",
   "es": "Usuarios que no están en la plataforma (creación automática desactivada)",
   "ja": "プラットフォームにいないユーザー(自動作成オフ)",
   "zh": "平台中不存在的用户(自动创建已关闭)"
  },
  "플레이그라운드": {
   "en": "Playground",
   "es": "Playground",
   "ja": "プレイグラウンド",
   "zh": "试验场"
  },
  "피처 뷰": {
   "en": "Feature view",
   "es": "Vista de características",
   "ja": "フィーチャービュー",
   "zh": "特征视图"
  },
  "피처 서비스": {
   "en": "Feature service",
   "es": "Servicio de características",
   "ja": "フィーチャーサービス",
   "zh": "特征服务"
  },
  "학습 데이터셋": {
   "en": "Training dataset",
   "es": "Conjunto de datos de entrenamiento",
   "ja": "学習データセット",
   "zh": "训练数据集"
  },
  "학습 데이터셋 갱신": {
   "en": "Updating a training dataset",
   "es": "Actualizar un conjunto de datos de entrenamiento",
   "ja": "学習データセットの更新",
   "zh": "更新训练数据集"
  },
  "학습 데이터셋 등록": {
   "en": "Registering a training dataset",
   "es": "Registrar un conjunto de datos de entrenamiento",
   "ja": "学習データセットの登録",
   "zh": "注册训练数据集"
  },
  "학습 데이터셋 버전 생성": {
   "en": "Creating a training dataset version",
   "es": "Crear una versión del conjunto de datos de entrenamiento",
   "ja": "学習データセットのバージョン作成",
   "zh": "创建训练数据集版本"
  },
  "학습 데이터셋 자격 저장": {
   "en": "Saving training dataset credentials",
   "es": "Guardar las credenciales del conjunto de datos de entrenamiento",
   "ja": "学習データセットの資格情報の保存",
   "zh": "保存训练数据集凭据"
  },
  "항목": {
   "en": "Item",
   "es": "Elemento",
   "ja": "項目",
   "zh": "项"
  },
  "환경 승격": {
   "en": "Environment promotion",
   "es": "Promoción de entorno",
   "ja": "環境の昇格",
   "zh": "环境晋升"
  },
  "환경별 배포 설정 변경": {
   "en": "Changing per-environment deployment settings",
   "es": "Cambiar la configuración de despliegue por entorno",
   "ja": "環境別デプロイ設定の変更",
   "zh": "更改各环境部署设置"
  }
 }
}
