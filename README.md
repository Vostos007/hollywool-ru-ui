# hollywool-ru-ui

Open part of the Hollywool.ru storefront: interface components and their tests.

This repository is published from a private repository; changes arrive as export commits.
Pull requests from outside collaborators are not accepted.

## Contents

- `panel/src/local/php_interface/hw_template_panel/urls.php` — link and map URL validation
  used by the template settings panel.
- `panel/tests/test_urls.py` — its contract tests (PHP CLI, no CMS needed).

## Run the tests

```
python3 -m venv .venv
.venv/bin/pip install pytest
.venv/bin/pytest -q panel/tests
```
