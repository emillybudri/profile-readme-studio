# GitHub setup, step by step

Walk the person through these steps one at a time, in plain words, and
confirm each before moving on. Never ask them to paste a token into the
chat: tokens go straight into GitHub's secret settings.

---

## Step 1 · The profile repository

GitHub shows a README on your profile when a **public** repository has
**exactly the same name as your username** and a `README.md` at its root.

- Already exists? Clone it: `gh repo clone <user>/<user>`.
- New one, from the browser: **github.com/new** → name `<user>` → Public →
  create. GitHub confirms: *"You found a secret! <user>/<user> is a special repository."*
- New one, from the terminal:

  ```bash
  gh repo create <user> --public --description "My GitHub profile"
  gh repo clone <user>/<user> && cd <user>
  ```

Copy the kit in, build, check, then commit and push (only with the person's go-ahead):

```bash
python scripts/build.py --readme
python scripts/check.py
git add . && git commit -m "feat: new profile README" && git push
```

Open `github.com/<user>`: the cards should show. Toggle GitHub's theme
(Settings → Appearance) to see the dark versions.

## Step 2 · Let the workflow commit

The workflow in `.github/workflows/profile.yml` rebuilds the daily card and the
activity panel every morning and commits the new SVGs. It already declares
`permissions: contents: write`. If the first run fails on `git push` with
`403` / `Permission denied to github-actions[bot]`:

**Repository → Settings → Actions → General → Workflow permissions →
"Read and write permissions" → Save.**

## Step 3 · The personal token (for views and private work)

Without a token the panel already shows public contributions, followers,
stars and the language mix of public repositories. A personal token adds:

| With the token | Why it needs one |
|---|---|
| **Profile views** (visits to `<user>/<user>`) | the traffic API is only open to tokens of people with push access; the workflow's own token cannot read it |
| **Private contributions** in the total | GitHub only reveals them to a token of the account owner |
| **Languages of private repositories** in the mix | private repositories are only listed for the owner |

### Option A · Fine-grained token (recommended: least privilege)

1. **github.com/settings/personal-access-tokens/new**
2. Name: `profile-readme`. Expiration: 1 year (set a calendar reminder).
3. Repository access: **All repositories** (needed for private languages), or
   **Only select repositories → `<user>/<user>`** if they only want views.
4. Repository permissions: **Administration → Read-only** (traffic views) and
   **Metadata → Read-only** (added automatically).
5. Generate and copy it.

### Option B · Classic token (simplest)

1. **github.com/settings/tokens/new**
2. Note `profile-readme`, expiration 1 year, scopes: **`repo`** and **`read:user`**.
3. Generate and copy it.

### Save it as a secret

**`<user>/<user>` → Settings → Secrets and variables → Actions → New repository secret**

- Name: `PROFILE_TOKEN`
- Secret: paste the token → Add secret.

It never appears in logs or in the repository. The workflow passes it to the
scripts as an environment variable.

## Step 4 · Count private contributions

On **github.com/<user>**, above the contribution calendar: **Contribution
settings → Private contributions** (check it). Visitors see the count, never
the private repository names. The panel then labels the total "PUBLIC + PRIVATE".

## Step 5 · Run it once

**`<user>/<user>` → Actions → Profile refresh → Run workflow.** In about a
minute a commit "chore: daily profile refresh" appears. Open the run log:

| Log line | Meaning |
|---|---|
| `rendered telemetry` | panel updated |
| `views need PROFILE_TOKEN … showing stars instead` | no token yet: stars shown in place of views |
| `views: HTTP 403 — token lacks traffic permission` | fine-grained: add Administration → Read; classic: add `repo` |
| `views: HTTP 401 — token invalid or expired` | create a new token, update the secret |
| `views: HTTP 404 — token cannot see …` | token does not include this repository |
| `graphql unavailable, falling back to public events` | calendar approximated from public events; check the token |

From now on it runs every day at the time in the `cron` line (UTC; GitHub may
delay scheduled runs by a few minutes at busy hours). It also runs after each
push that changes `brand.json`, `data/`, `assets/src/` or `scripts/`.

## Step 6 · Make sure your commits count

A commit shows up in the calendar only if:

- its **author email is a verified email on the account**
  (`git config user.email` → github.com/settings/emails), or the
  `<id>+<user>@users.noreply.github.com` address;
- it lands on the repository's **default branch** (or `gh-pages`), or is part of a merged PR;
- the repository is **not a fork** (fork commits count only after they merge upstream).

The workflow's own daily commit is made by `github-actions[bot]`, so it does
**not** inflate the person's stats. Good: the numbers stay honest.

To fix past commits with the wrong email, add that email to the account
(Settings → Emails); GitHub recounts automatically.

## Profile views: how they are counted

The traffic API returns only the **last 14 days**. Each run stores the daily
counts in `data/views.json` by date (re-running a day overwrites it, never
double counts), so the total grows from the day the token is added. To
carry over an old counter, put its value in `"inherited"`:

```json
{ "inherited": 5230, "days": {} }
```

## Localizing the activity panel

In `brand.json`:

```json
"telemetry": {
  "stats": ["views", "commits", "followers"],
  "utc_offset_hours": -3,
  "months": ["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"],
  "weekdays": ["seg", "qua", "sex"],
  "stamp_format": "%d.%m.%Y · %Hh%M",
  "labels": {
    "views": "ACESSOS AO PERFIL", "views_foot": "{n} PESSOAS EM 14 DIAS", "views_since": "DESDE SEMPRE",
    "commits": "CONTRIBUIÇÕES", "commits_foot": "ÚLTIMOS 12 MESES", "commits_foot_private": "PÚBLICOS + PRIVADOS",
    "followers": "SEGUIDORES", "followers_foot": "NO GITHUB",
    "stars": "ESTRELAS", "stars_foot": "EM TODOS OS REPOS",
    "repos": "REPOSITÓRIOS", "repos_foot": "PRÓPRIOS",
    "calendar": "CALENDÁRIO DE CONTRIBUIÇÕES", "languages": "MISTURA DE LINGUAGENS",
    "streak": "sequência {cur}d · recorde {best}d", "less": "menos", "more": "mais",
    "updated": "ATUALIZADO EM"
  }
}
```

`stats` takes any three of `views`, `commits`, `followers`, `stars`, `repos`.

## Troubleshooting

| Problem | Fix |
|---|---|
| README does not show on the profile | repository must be public, named exactly like the username, README at the root |
| Images broken on the profile | paths must be relative (`./assets/x.svg`) and the files committed |
| Old image after a push | GitHub's image cache: hard refresh; it updates within minutes |
| Scheduled runs stopped | in public repositories GitHub disables schedules after 60 days without repository activity: Actions → the workflow → Enable workflow |
| Calendar total differs from the profile page | the page counts by your timezone and includes private only if toggled; small differences are normal |
| Language mix dominated by HTML or notebooks | add them to `telemetry.ignore_languages` |
| Want to pause updates | Actions → Profile refresh → ⋯ → Disable workflow |
