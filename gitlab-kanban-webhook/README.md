# GitLab MR -> Hermes Kanban Webhook

Recebe eventos de Merge Request do GitLab e cria tarefas no Hermes Kanban para o perfil `devops` analisar.

Arquivos:
- `app.py`: API FastAPI.
- `.env`: configuração local, incluindo o Secret Token do GitLab.
- `hermes-gitlab-kanban-webhook.service`: unit systemd de usuário.

## Rodar manualmente

```bash
cd /home/tfoliveira/hermes-plugins/gitlab-kanban-webhook
.venv/bin/python -m pip install -r requirements.txt
set -a
source .env
set +a
.venv/bin/python -m uvicorn app:app --host "$HOST" --port "$PORT"
```

Health check:

```bash
curl http://127.0.0.1:8788/health
```

## Instalar como serviço systemd de usuário

```bash
mkdir -p ~/.config/systemd/user
cp /home/tfoliveira/hermes-plugins/gitlab-kanban-webhook/hermes-gitlab-kanban-webhook.service ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now hermes-gitlab-kanban-webhook.service
systemctl --user status hermes-gitlab-kanban-webhook.service --no-pager
```

Se precisar manter ativo após logout SSH:

```bash
sudo loginctl enable-linger "$USER"
```

## Configurar no GitLab

Em Project > Settings > Webhooks:

- URL: `http://SEU_HOST:8788/webhook/gitlab`
- Secret token: valor de `GITLAB_SECRET_TOKEN` no arquivo `.env`
- Trigger: Merge request events
- SSL verification: conforme o domínio/proxy usado

Para expor publicamente, use um reverse proxy HTTPS ou túnel como cloudflared/ngrok.

## Teste local

```bash
curl -X POST http://127.0.0.1:8788/webhook/gitlab \
  -H "Content-Type: application/json" \
  -H "X-Gitlab-Token: $(grep '^GITLAB_SECRET_TOKEN=' .env | cut -d= -f2-)" \
  -H "X-Gitlab-Event-UUID: teste-001" \
  -d @sample-payload.json
```
