# PSQLated - Python tool to create isolated Postgres containers with Podman or Docker

---

## Prerequisities

- uv is installed

---

## Usage

- Clone this repo
- cd to your project
- (Optinoal: set POSTGRES_PASSWORD POSTGRES_USER POSTGRES_DB env variables any way you want with any values you want)
- Call uv run --project <this-repo-path> psqlated
- Save the last three lines of output(especially container id)
- Check your .env - there is database URL

---

# License

MIT
