"""Pulls the latest LinkedIn posts published through Typefully into data/linkedin.json.
Runs daily from GitHub Actions. Needs the repository secret TYPEFULLY_API_KEY."""
import json, os, urllib.request

KEY = os.environ.get('TYPEFULLY_API_KEY')
SOCIAL_SET = os.environ.get('TYPEFULLY_SOCIAL_SET', '385688')
PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'linkedin.json')

if not KEY:
    raise SystemExit('TYPEFULLY_API_KEY is not set; keeping the current list.')

url = f'https://api.typefully.com/v2/social-sets/{SOCIAL_SET}/drafts?status=published&order_by=-published_at&limit=20'
req = urllib.request.Request(url, headers={'Authorization': f'Bearer {KEY}', 'Accept': 'application/json'})
data = json.load(urllib.request.urlopen(req, timeout=30))

posts = []
for d in data.get('results', []):
    u = d.get('linkedin_published_url')
    if u:
        posts.append({'url': u, 'title': d.get('draft_title') or (d.get('preview') or '')[:80],
                      'published_at': d.get('linkedin_post_published_at') or d.get('published_at')})

old = json.load(open(PATH)) if os.path.exists(PATH) else []
seen = {p['url'] for p in posts}
merged = posts + [p for p in old if p['url'] not in seen]
merged.sort(key=lambda p: p.get('published_at') or '', reverse=True)
json.dump(merged[:10], open(PATH, 'w'), indent=2)
print(f'{len(merged[:10])} posts saved')
