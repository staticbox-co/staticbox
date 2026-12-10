async function run(environment, checkPage) {
  const apiKey = environment.STATICBOX_API_KEY?.trim();
  if (!apiKey || apiKey === '$(STATICBOX_API_KEY)') {
    throw new Error('Set and map the secret STATICBOX_API_KEY variable for this task.');
  }

  return checkPage({
    apiKey,
    allowedHost: environment.INPUT_ALLOWEDHOST,
    pageUrl: environment.INPUT_PAGEURL,
    expectedText: environment.INPUT_EXPECTEDTEXT,
  });
}

if (require.main === module) {
  const { checkPage } = require('./check-page.cjs');
  run(process.env, checkPage).then((status) => {
    console.log('StaticBox found the release marker (HTTP ' + status + ').');
  }).catch((error) => {
    console.error('StaticBox staging check failed. ' + error.message);
    process.exitCode = 1;
  });
}

module.exports = { run };
