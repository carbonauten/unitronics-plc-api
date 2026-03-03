# Unitronics PLC API

Flask HTTP API for reading and writing tags on Unitronics PLCs (Modbus TCP or vendor protocol).

## Endpoints

- `GET /health` — health check
- `GET /plc/config` — current PLC connection config (host, port, unit_id)
- `POST /plc/read` — read a tag (body: `{ "address": "40001", "type": "int" }`)
- `POST /plc/write` — write a tag (body: `{ "address": "40001", "type": "int", "value": 5 }`)

## Configuration

Env vars: `PLC_HOST` (default 127.0.0.1), `PLC_PORT` (default 502), `PLC_UNIT_ID` (default 1).

The default `PLCClient` is a stub. Replace `read_tag`/`write_tag` in `plc_client.py` with a real Modbus TCP client (e.g. pymodbus) or vendor SDK for your Unitronics model.

## Local development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python app.py
```

## CI

GitHub Actions runs `pytest` on push/PR (see `.github/workflows/ci.yml`).
