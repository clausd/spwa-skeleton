# spwa-skeleton

The lean starter cloned by `spwa init`.

## What's here

- FastAPI backend at `src/spwa_skeleton/main.py` (login + signup wired via `spwa.identity`).
- Static Vue login/signup UI at `static/index.html` (loads Vue 3 from CDN — no build step).
- Email verification template at `email_templates/verify_email.txt`.
- `spwa.toml` declaring the four capabilities (only `cron` disabled).

## Deploy it

```bash
spwa configure <stack-name> mail    # once per stack
spwa configure <stack-name> db      # once per stack
spwa configure <stack-name> identity
spwa deploy
```

## What to change next

- Rename the package: rename `src/spwa_skeleton/` and update `spwa.toml`'s `[app].package`.
- Delete `/hello` in `main.py` and add your own routes.
- Add a migration in `migrations/001-init.sql` for your app's tables.

For a richer example that exercises the DB + cron capabilities end-to-end, see the [spwa-todo](https://github.com/clausd/spwa-todo) reference app.

## License

[MPL-2.0](LICENSE). The skeleton is a starting point — after `spwa init` you
own the copy and can change the license, but if you keep this file, please
keep the LICENSE next to it.
