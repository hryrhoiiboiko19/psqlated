import os
import secrets
import shutil
import socket
import subprocess
import sys
from os import environ, getcwd


def is_port_free(port: int, host: str = "127.0.0.1") -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            sock.bind((host, port))
        except OSError:
            return False
        return True


def find_free_port(host: str = "127.0.0.1", start: int = 5000, end: int = 6000) -> int:
    for port in range(start, end + 1):
        if is_port_free(port, host=host):
            return port
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind((host, 0))
        return int(sock.getsockname()[1])


def pick_free_port(
    start: int = 5000,
    end: int = 6000,
    attempts: int = 50,
    host: str = "127.0.0.1",
) -> int:
    for _ in range(attempts):
        candidate = secrets.randbelow(end - start + 1) + start
        if is_port_free(candidate, host=host):
            return candidate
    return find_free_port(host=host, start=start, end=end)


def setup(pg_version: str, path: str) -> None:
    suffix = secrets.token_hex(3)
    container_name = f"db_{suffix}"
    db_name = environ.get("POSTGRES_DB") or f"db_{suffix}"
    db_user = environ.get("POSTGRES_USER") or f"user_{suffix}"
    db_password = environ.get("POSTGRES_PASSWORD") or secrets.token_urlsafe(16)
    db_port = pick_free_port()
    db_volume_path = f"{path}/postgres_data_{suffix}"
    db_volume = f"{db_volume_path}:/var/lib/postgresql/data"
    image = f"docker.io/library/postgres:{pg_version}"
    oci_provider = "podman" if shutil.which("podman") else "docker"
    db_volume_suffix = ":Z" if oci_provider == "podman" else ""

    subprocess.run([oci_provider, "pull", image], check=True)

    os.mkdir(db_volume_path)

    try:
        result = subprocess.run(
            [
                oci_provider,
                "run",
                "-d",
                "--name",
                container_name,
                "-e",
                f"POSTGRES_DB={db_name}",
                "-e",
                f"POSTGRES_USER={db_user}",
                "-e",
                f"POSTGRES_PASSWORD={db_password}",
                "-p",
                f"{db_port}:5432",
                "-v",
                db_volume + db_volume_suffix,
                image,
            ],
            capture_output=True,
            text=True,
            check=True,
        )
    except subprocess.CalledProcessError as exc:
        print(exc.stderr, file=sys.stderr)
        raise
    container_id = f"Container ID: {result.stdout.strip()}"
    result_data = (
        f"Name: {container_name} | DB: {db_name} | User: {db_user} | Port: {db_port}"
    )
    print(container_id)
    print(result_data)


def init() -> None:
    path = getcwd()
    raw_version = input("Type postgres version (15-trixie by default): ").strip()
    pg_version = raw_version or "15-trixie"

    if not (
        environ.get("POSTGRES_PASSWORD")
        and environ.get("POSTGRES_USER")
        and environ.get("POSTGRES_DB")
    ):
        print("Some or all env vars missing; generating defaults where needed.")

    setup(pg_version, path)


def main() -> None:
    print("Hello from psqlated!")
    init()
