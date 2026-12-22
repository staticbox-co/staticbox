# Check a staging release in Jenkins

After deployment, open your staging page in Chrome and verify a visible release marker. Jenkins publishes the result alongside your other tests. A page error, unexpected hostname, or missing marker fails the smoke check.

1. Use a Jenkins agent with Node.js 22 or later and the Jenkins Pipeline, Credentials Binding, and JUnit plugins. [Credentials Binding](https://www.jenkins.io/doc/pipeline/steps/credentials-binding/) · [JUnit step](https://www.jenkins.io/doc/pipeline/steps/junit/)
2. Open [StaticBox pipeline setup](https://staticbox.co/staging?ref=jenkins_staging_check#pipeline), choose **Open pipeline setup**, then **Create pipeline key**. Add your email in the box to keep it for the free seven-day trial. After that, it's $5 per month per browser. Store the key as a Jenkins **Secret text** credential named `staticbox-api-key`.
3. Copy [Jenkinsfile](Jenkinsfile) to the repository root and [check-release.mjs](check-release.mjs) to `scripts/check-release.mjs`. Set `STATICBOX_STAGING_HOST` to the exact hostname of a staging site you operate. Keep this job on a trusted branch that can access the Jenkins credential.
4. Run **Build with Parameters**. Enter the final `STAGING_URL` and the `RELEASE_MARKER` shown on that page. The full deployed commit SHA is a useful marker when the build renders it as visible text.
5. Open **Test Result** in the build and look for **Release marker in Chrome**. Once the sample run passes, put the stage after your deploy job and pass the URL and marker from that deployment.

Use a dedicated StaticBox for CI checks alongside interactive browser sessions. The JUnit report contains the check result and response status without page text or the API key. [StaticBox browser API](https://staticbox.co/docs)
