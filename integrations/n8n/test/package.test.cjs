const assert = require('node:assert/strict');
const { test } = require('node:test');

test('the installed node exposes the browser operations and uses one fixed API origin', () => {
	const { StaticBox } = require('../dist/nodes/StaticBox/StaticBox.node.js');
	const { StaticBoxApi } = require('../dist/credentials/StaticBoxApi.credentials.js');
	const node = new StaticBox().description;
	const credential = new StaticBoxApi();
	assert.equal(node.usableAsTool, true);
	assert.equal(node.requestDefaults.baseURL, 'https://staticbox.co');
	assert.equal(credential.test.request.baseURL, node.requestDefaults.baseURL);
	assert.equal(credential.test.request.url, '/api/me');
	assert.equal(node.credentials[0].name, credential.name);
	assert.equal(credential.properties[0].typeOptions.password, true);
	const operations = node.properties.find(({ name }) => name === 'operation').options;
	assert.deepEqual(operations.map(({ routing }) => routing.request), [
		{ method: 'POST', url: '/api/browser/check_page' },
		{ method: 'GET', url: '/api/me' },
		{ method: 'POST', url: '/api/browser/navigate' },
		{ method: 'POST', url: '/api/browser/stop' },
	]);
	const url = node.properties.find(({ name }) => name === 'url');
	assert.equal(url.required, true);
	assert.deepEqual(url.displayOptions.show.operation, ['checkPage', 'openUrl']);
	assert.deepEqual(url.routing.send, { type: 'body', property: 'url' });
});
