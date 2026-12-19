import glob, json, os, sys
import requests

project = 'Yidb4MxO'
base = 'https://api.modrinth.com'
s = requests.Session()
s.headers.update({'Authorization': os.environ['MODRINTH_TOKEN'], 'User-Agent': 'liwwyy/PlusCosmeticsUnlocker (github.com/liwwyy/PlusCosmeticsUnlocker)'})
def call(method, path, **kwargs):
    response = s.request(method, base + path, timeout=90, **kwargs)
    if not response.ok:
        print(f'{method} {path}: {response.status_code} {response.text}', flush=True)
        raise SystemExit(1)
    return response.json() if response.content else None

versions = ['26.4.1']
existing = call('GET', f'/v2/project/{project}/version')
for version in versions:
    number = f'1.0.3+mc{version}'
    match = next((v for v in existing if v['version_number'] == number), None)
    if match:
        call('PATCH', '/v3/version/' + match['id'], json={'environment':'client_only'})
        print(f'{version}: already uploaded', flush=True)
        continue
    paths = glob.glob(f'jars/pluscosmeticunlocker-{number}.jar')
    if len(paths) != 1:
        raise SystemExit(f'Missing jar for {version}')
    info = {'name': f'1.0.3 for Minecraft {version}', 'version_number': number, 'project_id': project, 'game_versions': [version], 'loaders': ['fabric'], 'version_type': 'release', 'featured': False, 'dependencies': [{'project_id':'Iw9mZi4a','dependency_type':'required'}, {'project_id':'AibBIVmj','dependency_type':'required'}], 'file_parts':['file'], 'primary_file':'file', 'status':'listed'}
    with open(paths[0], 'rb') as f:
        result = call('POST', '/v2/version', files={'data': (None,json.dumps(info),'application/json'), 'file': (os.path.basename(paths[0]),f,'application/java-archive')})
    call('PATCH', '/v3/version/' + result['id'], json={'environment':'client_only'})
    print(f'{version}: uploaded', flush=True)
