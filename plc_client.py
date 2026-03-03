import os
from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class PLCConfig:
    host: str
    port: int = 502  # Modbus TCP default
    unit_id: Optional[int] = 1  # Modbus slave/unit ID


class PLCClient:
    """
    Thin abstraction for a Unitronics PLC connection.

    Unitronics PLCs often support Modbus TCP; Unistream models may use
    Modbus or proprietary protocols. This stub does NOT talk to a real PLC.
    Replace read_tag/write_tag with a concrete driver, e.g.:
    - pymodbus for Modbus TCP/RTU
    - Vendor SDK for Unistream if available.
    """

    def __init__(self, config: PLCConfig) -> None:
        self._config = config

    @property
    def config(self) -> PLCConfig:
        return self._config

    def read_tag(self, address: str, data_type: str) -> Any:
        """Placeholder: replace with Modbus read (holding reg, coil, etc.)."""
        if data_type.lower() in {"int", "dint", "word", "uint"}:
            return 0
        if data_type.lower() in {"bool", "boolean"}:
            return False
        return f"mock-value-for-{address}"

    def write_tag(self, address: str, data_type: str, value: Any) -> None:
        """Placeholder: replace with Modbus write."""
        return None


def load_plc_config_from_env() -> PLCConfig:
    host = os.getenv("PLC_HOST", "127.0.0.1")
    port_s = os.getenv("PLC_PORT", "502")
    unit_s = os.getenv("PLC_UNIT_ID", "1")
    try:
        port = int(port_s)
    except ValueError:
        port = 502
    try:
        unit_id = int(unit_s)
    except ValueError:
        unit_id = 1
    return PLCConfig(host=host, port=port, unit_id=unit_id)
