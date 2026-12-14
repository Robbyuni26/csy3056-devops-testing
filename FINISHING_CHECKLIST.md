# Final steps before submission

The local project files and tests are prepared. Complete these account-based steps yourself and update the report with your actual evidence.

## GitHub

1. Create a public repository and upload the contents of this project folder, excluding `.venv`, `dist`, `render` and Python cache folders.
2. Add the repository URL to the report.
3. Make a feature branch for the `may_contain` regression demonstration. Temporarily change the component so it checks only `contains`, commit and push that change, and open a pull request. Do not merge it while the regression is failing.
4. Restore the correct `contains` and `may_contain` check in a corrective commit, push it, and merge the pull request after Jenkins passes.

## Jenkins

1. Configure a Pipeline job that retrieves the public GitHub repository and uses its `Jenkinsfile`.
2. Use a Jenkins agent (Windows or Linux) with Python 3.11+, Git and Docker available. The Jenkinsfile picks `bat` or `sh` automatically. Confirm the agent can run Docker (on Windows, Docker Desktop must be running).
3. Run the feature-branch build and capture the stage view and console output showing the regression stage fail and later release stages not run.
4. Push the correction and capture the successful build, test reports, archived ZIP, Docker tag and container output.
5. Record the build numbers and commit hashes, then add them to the report and video.

## Submission

1. Update the report with the public repository URL, pull request, real Jenkins results and Docker evidence. Keep claims consistent with the evidence.
2. Record a video under 10 minutes showing the code, repository history, failed and successful Jenkins builds, archived artifact and running container. Make the link accessible to the marker.
3. Put the final report, source, tests, configuration, required screenshots/logs and video-link text file in the NILE submission ZIP. Ensure the ZIP matches the final GitHub repository.
