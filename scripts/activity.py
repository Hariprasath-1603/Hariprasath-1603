"""Generate a trailing 52-week contribution graph and public repository dashboard."""
from datetime import date, timedelta
import json
import os
from urllib.request import Request, urlopen

from art import A, DIM, M, V, dot, label, save, wire

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(privacy: PUBLIC, ownerAffiliations: OWNER, first: 8,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes { name pushedAt }
    }
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""


def render(days, repos=None):
    end = max(days)
    start = end - timedelta(days=363)
    values = [days[start + timedelta(days=i)] for i in range(364)]
    if any(type(v) is not int or v < 0 for v in values):
        raise ValueError('Invalid contribution count')
    art = label(36,45,f'{sum(values):,} contributions',27,M,'start')
    art += label(966,44,f'{start}  —  {end}',20,DIM,'end')
    points = ''
    previous = {}
    peak = max(values) or 1
    for i, count in enumerate(values):
        week, row = divmod(i,7)
        x, y = 108 + 16.7*week, 82 + row*18
        if not week:
            art += label(34,y+5,(start+timedelta(days=row)).strftime('%a'),15,DIM,'start')
        strength = (count/peak)**.5
        if count:
            for near in (row, row-1 if week%2 else row+1):
                if (week-1,near) in previous:
                    a,b = previous[week-1,near]
                    art += wire(f'M{a:.1f} {b}L{x:.1f} {y}',V,False)
            previous[week,row] = x,y
        color = '#344358' if not count else (M if strength < .65 else A)
        attrs = 'class="pulse"' if count and week == 51 else ''
        points += dot(x,y,round(2+5*strength,1),color,attrs)
    art += points + label(36,248,f'{sum(v>0 for v in values)} active days',20,'#eff7ff','start')
    art += label(500,248,f'{sum(values[-7:])} in the last 7 days',20)
    art += label(964,248,f'Peak day   {max(values)}',20,A,'end')
    if repos:
        latest = next((r for r in repos['nodes'] if r['pushedAt'] and r['name'].lower()!=os.environ['OWNER'].lower()),None)
        art += label(36,294,f"{repos['totalCount']} public repositories",19,DIM,'start')
        if latest:
            art += label(964,294,f"Latest push outside profile   {latest['name'][:25]}   {latest['pushedAt'][:10]}",18,DIM,'end')
    save('assets/neural-contributions',322 if repos else 278,'GitHub contributions over 52 weeks',art)


if __name__ == '__main__':
    request = Request('https://api.github.com/graphql',
                      data=json.dumps({'query': QUERY, 'variables': {'login': os.environ['OWNER']}}).encode(),
                      headers={'Authorization': 'Bearer '+os.environ['GH_TOKEN'], 'Content-Type':'application/json'})
    with urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get('errors'):
        raise RuntimeError(result['errors'])
    user = result['data']['user']
    calendar = user['contributionsCollection']['contributionCalendar']
    render({date.fromisoformat(d['date']): d['contributionCount']
            for w in calendar['weeks'] for d in w['contributionDays']}, user['repositories'])
