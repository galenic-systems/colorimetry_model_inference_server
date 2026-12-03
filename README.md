# Colorimetry Model Inference Server

A web app by Galenic that predicts metal concentration from colorimetric readings. Enter R, G and B values, pick a model, and see the predicted concentration immediately.

> **Status:** in development. The application code is not in the repository yet. The run and deploy steps below describe the target setup from the [MVP spec](docs/specs/001-mvp.md) and will work once it is built.

## Overview

| Model     | File                                     | Output |
| --------- | ---------------------------------------- | ------ |
| Iron (Fe) | `models/fe_concentration_model.joblib`   | ppm    |
| Lead (Pb) | `models/lead_concentration_model.joblib` | ppm    |

- **Input:** R, G, B, each from 0 to 255 with at most 2 decimal places (e.g. `180.92`).
- **Output:** predicted concentration in ppm.
- **Stack:** FastAPI, Jinja2, htmx, Alpine.js, scikit-learn 1.9.1.

Documentation: [MVP spec](docs/specs/001-mvp.md) · [Design system](docs/design-system.md)

## Data and acknowledgements

This is a joint work between PT Galenic Systems Indonesia and Departemen Analisis Farmasi dan Kimia Medisinal (AFKM), Fakultas Farmasi, [Universitas Padjadjaran](https://www.unpad.ac.id/).

The data used to train the models was collected by Universitas Padjadjaran, Galenic's joint-venture partner.

## Run locally

Requirements: Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000>.

Run the tests:

```bash
uv run pytest
```

### Configuration

| Variable     | Default    | Description                        |
| ------------ | ---------- | ---------------------------------- |
| `MODELS_DIR` | `./models` | Directory holding `.joblib` models |

### API

```bash
curl -X POST http://127.0.0.1:8000/api/predict \
  -H 'Content-Type: application/json' \
  -d '{"model": "fe", "r": 180.92, "g": 85, "b": 200.5}'
```

| Method | Path           | Description              |
| ------ | -------------- | ------------------------ |
| GET    | `/api/models`  | List models              |
| POST   | `/api/predict` | Predict a concentration  |
| GET    | `/healthz`     | Health check             |

## Deploy to a VPS

The app runs under systemd behind Nginx, without Docker. The steps assume Ubuntu/Debian, a domain pointing at the server, and these placeholders:

- `example.com`: your domain
- `/opt/colorimetry`: install directory
- `colorimetry`: system user that runs the app

### 1. Prepare the server

```bash
sudo apt update
sudo apt install -y nginx certbot python3-certbot-nginx rsync curl
curl -LsSf https://astral.sh/uv/install.sh | sudo env UV_INSTALL_DIR=/usr/local/bin sh
sudo useradd --system --create-home --shell /usr/sbin/nologin colorimetry
sudo mkdir -p /opt/colorimetry
sudo chown colorimetry: /opt/colorimetry
```

### 2. Copy the project and install dependencies

From your machine, in the project directory:

```bash
rsync -av --exclude .git --exclude .venv --exclude .DS_Store ./ user@example.com:/tmp/colorimetry/
```

On the server:

```bash
sudo rsync -a --delete --exclude .venv --chown=colorimetry: /tmp/colorimetry/ /opt/colorimetry/
cd /opt/colorimetry
sudo -u colorimetry -H uv sync --frozen --no-dev
```

If the server's Python is older than 3.12, uv downloads a suitable version.

### 3. Create the systemd service

`/etc/systemd/system/colorimetry.service`:

```ini
[Unit]
Description=Colorimetry Model Inference Server
After=network.target

[Service]
User=colorimetry
WorkingDirectory=/opt/colorimetry
Environment=MODELS_DIR=/opt/colorimetry/models
ExecStart=/opt/colorimetry/.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now colorimetry
curl http://127.0.0.1:8000/healthz
```

### 4. Configure Nginx and TLS

`/etc/nginx/sites-available/colorimetry`:

```nginx
server {
    listen 80;
    server_name example.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/colorimetry /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d example.com
```

### 5. Restrict access

The MVP has no authentication, so anyone who can reach the domain can use it. To require a password:

```bash
sudo apt install -y apache2-utils
sudo htpasswd -c /etc/nginx/.colorimetry_htpasswd <username>
```

Add inside the `location /` block of the HTTPS server, then reload Nginx:

```nginx
auth_basic "Colorimetry";
auth_basic_user_file /etc/nginx/.colorimetry_htpasswd;
```

### Update a deployment

Repeat step 2, then:

```bash
sudo systemctl restart colorimetry
```

Logs: `sudo journalctl -u colorimetry -f`

## Security

`.joblib` files are Python pickles and can run arbitrary code when loaded. Only put model files you trust in `models/`.

## License

[Apache License 2.0](LICENSE). Copyright 2026 PT Galenic Systems Indonesia. See [NOTICE](NOTICE).
