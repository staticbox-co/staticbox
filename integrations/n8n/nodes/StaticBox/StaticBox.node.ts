import { NodeConnectionTypes, type INodeType, type INodeTypeDescription } from 'n8n-workflow';
import codex from './StaticBox.node.json';

export class StaticBox implements INodeType {
	description: INodeTypeDescription = {
		displayName: 'StaticBox',
		name: 'staticBox',
		icon: { light: 'file:../../icons/staticbox.svg', dark: 'file:../../icons/staticbox.svg' },
		group: ['transform'],
		codex,
		version: 1,
		subtitle: '={{$parameter["operation"]}}',
		description: 'Open and check web pages in a persistent StaticBox browser',
		defaults: { name: 'StaticBox' },
		usableAsTool: true,
		inputs: [NodeConnectionTypes.Main],
		outputs: [NodeConnectionTypes.Main],
		credentials: [{ name: 'staticBoxApi', required: true }],
		requestDefaults: {
			baseURL: 'https://staticbox.co',
			headers: { Accept: 'application/json', 'Content-Type': 'application/json' },
		},
		properties: [
			{
				displayName: 'Operation',
				name: 'operation',
				type: 'options',
				noDataExpression: true,
				options: [
					{
						name: 'Check Page',
						value: 'checkPage',
						action: 'Check a page for browser errors',
						description: 'Check a page for request failures, broken images, and layout overflow',
						routing: { request: { method: 'POST', url: '/api/browser/check_page' } },
					},
					{
						name: 'Get Box Status',
						value: 'getBoxStatus',
						action: 'Get the box status',
						description: 'Get the current box and billing status',
						routing: { request: { method: 'GET', url: '/api/me' } },
					},
					{
						name: 'Open URL',
						value: 'openUrl',
						action: 'Open a URL in the browser',
						description: 'Open a page and return its title, status, and accessibility snapshot',
						routing: { request: { method: 'POST', url: '/api/browser/navigate' } },
					},
					{
						name: 'Stop Browser',
						value: 'stopBrowser',
						action: 'Stop the browser',
						description: 'Stop the running browser and keep its profile for the next run',
						routing: { request: { method: 'POST', url: '/api/browser/stop' } },
					},
				],
				default: 'openUrl',
			},
			{
				displayName: 'URL',
				name: 'url',
				type: 'string',
				displayOptions: { show: { operation: ['checkPage', 'openUrl'] } },
				default: '',
				placeholder: 'https://example.com/',
				required: true,
				description: 'HTTP or HTTPS address to open in the StaticBox browser',
				routing: { send: { type: 'body', property: 'url' } },
			},
		],
	};
}
