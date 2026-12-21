"""Write the 5 newest posts from fanzru.dev between the posts markers in README.md."""
import json, re, urllib.request

with urllib.request.urlopen("https://fanzru.dev/api/content/posts", timeout=30) as r:
    data = json.load(r)
posts = data if isinstance(data, list) else data.get("items", [])
posts = sorted(posts, key=lambda p: p.get("published_at") or "", reverse=True)[:5]
assert posts, "no posts from the API"  # keep the old list instead of writing an empty one

lines = [f"- [{p['title']}](https://fanzru.dev/blog/{p['slug']}) · {(p.get('published_at') or '')[:10]}" for p in posts]
readme = open("README.md", encoding="utf-8").read()
block = "<!-- posts:start -->\n" + "\n".join(lines) + "\n<!-- posts:end -->"
new = re.sub(r"<!-- posts:start -->.*?<!-- posts:end -->", lambda _: block, readme, flags=re.S)
open("README.md", "w", encoding="utf-8").write(new)
