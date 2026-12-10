const assert = require('node:assert/strict');
const test = require('node:test');
const { run } = require('./StaticBoxStagingCheck/index.cjs');

const environment = {
  STATICBOX_API_KEY: 'test-secret',
  INPUT_ALLOWEDHOST: 'staticbox.co',
  INPUT_PAGEURL: 'https://staticbox.co/staging/demo',
  INPUT_EXPECTEDTEXT: 'Page loaded',
};

test('maps Azure task inputs and reports the HTTP result', async () => {
  const result = await run(environment, async (inputs) => {
    assert.deepEqual(inputs, {
      apiKey: 'test-secret',
      allowedHost: 'staticbox.co',
      pageUrl: 'https://staticbox.co/staging/demo',
      expectedText: 'Page loaded',
    });
    return 200;
  });
  assert.equal(result, 200);
});

test('requires the project key to be passed in the environment', async () => {
  await assert.rejects(run({ ...environment, STATICBOX_API_KEY: ' ' }, () => {
    assert.fail('called the browser without a project key');
  }), /map the secret STATICBOX_API_KEY variable/);
});

test('a wrong release marker fails the task', async () => {
  await assert.rejects(run(environment, async () => {
    throw new Error('The release marker was not found.');
  }), /release marker was not found/);
});
