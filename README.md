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
- Save the last two lines of output(especially container id)
- Check your .env - there is database URL

---

# Example

```
projects/example
➜ uv run --project $HOME/<psqlated-path>/psqlated psqlated
Built psqlated @ file://$HOME/<psqlated-path>/psqlated
Uninstalled 1 package in 0.88ms
Installed 1 package in 3ms
Hello from psqlated!
Type postgres version (15-trixie by default):
Some or all env vars missing; generating defaults where needed.
Trying to pull docker.io/library/postgres:15-trixie...
Getting image source signatures
<a lot of docker/podman things>
Writing manifest to image destination
a6c6bbb2e8908a4efd6a04dbbcd7098fe3f63136c34a5e633c63edc1b89d0b11

Container ID: e745bf24cedc6f8ce23d99898d5008f0dbc65f07f4f7fccf67e27646f52777ce
Name: db_00a654 | DB: db_00a654 | User: user_00a654 | Port: 5805 | DB URL: DATABASE_URL: postgresql://user_00a654:9eVK1twuqMzgEeWo23zN2A@localhost/db_00a654
```

---

i

# License

MIT
