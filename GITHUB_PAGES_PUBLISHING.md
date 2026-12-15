# Publish the NexaBank prototype on GitHub Pages

1. Sign in to GitHub and create a **new public repository** (example name: `nexabank-complaint-intelligence`). Do not include your student number or private details in the repository name or files.
2. Open the repository and choose **Add file → Upload files**.
3. Upload the *contents* of the `NexaBank_Project` folder to the repository root. Make sure `index.html`, `app.html`, `app.js`, `style.css` and `summary.json` are at the root level.
4. Commit the files to the `main` branch.
5. Open **Settings → Pages**.
6. Under Build and deployment, choose **Deploy from a branch**.
7. Select branch `main` and folder `/ (root)`, then save.
8. Wait for GitHub Pages to publish. The landing page should appear at `https://YOUR-USERNAME.github.io/REPOSITORY-NAME/`; the decision view is `/app.html`.
9. Open the public URL in a private/incognito browser and on a phone. Complete all six tests in `evidence/test_log_template.csv`. Do not mark tests passed until you have performed them.
10. Add the final GitHub Pages URL and repository URL to your PDF cover page. Keep the public site live until marks are released.

## Important
- Upload the summary and site files, not the 394 MB raw CSV. The source-data README gives exact download instructions.
- Do not upload student numbers, personal data, unredacted complaint narratives, credentials or API keys.
- The customer concern form is a browser-local demonstration only. It is not connected to a bank.
