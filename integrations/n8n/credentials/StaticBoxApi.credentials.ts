import type {
	IAuthenticateGeneric,
	ICredentialTestRequest,
	ICredentialType,
	Icon,
	INodeProperties,
} from 'n8n-workflow';

export class StaticBoxApi implements ICredentialType {
	name = 'staticBoxApi';
	displayName = 'StaticBox API';
	icon: Icon = { light: 'file:../icons/staticbox.svg', dark: 'file:../icons/staticbox.svg' };
	documentationUrl = 'https://github.com/staticbox-co/staticbox/tree/main/integrations/n8n#credentials';
	properties: INodeProperties[] = [
		{
			displayName: 'API Key',
			name: 'apiKey',
			type: 'string',
			typeOptions: { password: true },
			default: '',
			required: true,
			description: 'Create an agent key under Connect in your StaticBox dashboard',
		},
	];
	authenticate: IAuthenticateGeneric = {
		type: 'generic',
		properties: { headers: { Authorization: '=Bearer {{$credentials.apiKey}}' } },
	};
	test: ICredentialTestRequest = {
		request: { baseURL: 'https://staticbox.co', url: '/api/me', method: 'GET' },
	};
}
