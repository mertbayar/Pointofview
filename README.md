# Point of View by Youth

A student-led publication for essays and research on history, economics, culture and technology. Readers can browse articles by topic and follow an author's work. Writers can draft an essay and preview it before submission.

## Preview the site

Use Python 3 from the repository root.

```sh
git clone https://github.com/mertbayar/Pointofview.git
cd Pointofview
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [the homepage](http://127.0.0.1:8000/). No frontend build step is required. The site loads external fonts and the Supabase client. A local web server does not create an isolated database. Use a separate development backend before testing submissions or account changes.

## Find your way around

| Task | Start here |
| --- | --- |
| Change the homepage or section navigation | `index.html` |
| Review article and project listings | `articles.html`, `projects.html` |
| Work on the writing experience | `add-essay.html` |
| Adjust shared styling and interactions | `style.css`, `script.js` |
| Inspect the database integration | `db.js` |

## Check a change

Run the offline checks with Python 3. No third-party packages are required.

```sh
python3 tests/test_homepage.py -v
```

The checks cover same-page navigation targets, reader and writer routes, and local stylesheets and scripts. They do not exercise JavaScript or contact the database.

For a visual change, check the homepage at desktop and mobile widths. Navigate by keyboard to Articles and Projects. Open the editor and compare a draft with its preview without submitting it.

## Contributing

Open an issue with the affected page, steps to reproduce and expected behavior. For a pull request, explain the reader or writer problem, include your test results and attach a screenshot for visible changes. Keep credentials and unpublished drafts out of commits.
