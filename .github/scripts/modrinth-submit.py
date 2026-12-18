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

versions = ['1.8.9','1.21.1','1.21.4','1.21.5','1.21.8','1.21.10','1.21.11','26.1','26.1.1','26.1.2','26.2','26.3','26.4']
existing = call('GET', f'/v2/project/{project}/version')
for version in versions:
    number = f'1.0.2+mc{version}'
    if any(v['version_number'] == number for v in existing):
        print(f'{version}: already uploaded', flush=True)
        continue
    paths = glob.glob(f'jars/pluscosmeticunlocker-1.0.2+mc{version}.jar')
    if len(paths) != 1:
        raise SystemExit(f'Missing jar for {version}')
    info = {'name': f'1.0.2 for Minecraft {version}', 'version_number': number, 'project_id': project, 'game_versions': [version], 'loaders': ['ornithe' if version == '1.8.9' else 'fabric'], 'version_type': 'release', 'featured': False, 'dependencies': [{'project_id':'Iw9mZi4a','dependency_type':'required'}, {'project_id':'AibBIVmj','dependency_type':'required'}], 'file_parts':['file'], 'primary_file':'file', 'status':'listed'}
    with open(paths[0], 'rb') as f:
        call('POST', '/v2/version', files={'data': (None,json.dumps(info),'application/json'), 'file': (os.path.basename(paths[0]),f,'application/java-archive')})
    print(f'{version}: uploaded', flush=True)

# Set the explicit environment required for project review.
current = call('GET', f'/v2/project/{project}/version')
for version in current:
    if version['version_number'].startswith('1.0.2+mc'):
        call('PATCH', '/v3/version/' + version['id'], json={'environment':'client_only'})
        print('Set client environment', version['version_number'], flush=True)

# Archive the earlier, differently named builds only after every replacement exists.
for version in existing:
    if version['version_number'].startswith('1.0.1+mc') and version['status'] != 'archived':
        call('PATCH', '/v2/version/' + version['id'], json={'status':'archived'})
        print('Archived',version['version_number'],flush=True)

call('PATCH', f'/v3/project/{project}/disclosures', json={'set':[
    {'type':'ai_content','uses':['text'], 'note':'The project page was written with AI assistance; the port and build configuration also received AI assistance.'},
    {'type':'derivative_work','sources':[{'label':'Cosmetics Unlocker by Directives','link':'https://github.com/DirectivesMods/CosmeticsUnlocker','note':'Port published with the original author’s permission.'}]}
], 'remove':[]})
with open('src/main/resources/assets/cosmeticsunlocker/icon.png','rb') as icon:
    call('PATCH', f'/v2/project/{project}/icon?ext=png', data=icon.read(), headers={'Content-Type':'image/png'})
print('Disclosures and icon updated',flush=True)
call('PATCH', f'/v3/project/{project}', json={'environment':'client_only'})
print('Project environment updated',flush=True)
call('PATCH', f'/v2/project/{project}', json={'status':'processing','requested_status':'approved'})
print('Submitted for review',flush=True)
