from http.server import ThreadingHTTPServer
from urllib.parse import urlparse
import run_voice_livefix as live

base = live.base
_original_home = base.home


def _founders_section():
    return r'''<section id="founders-club" style="max-width:980px;margin:26px auto;padding:0 18px">
  <div style="padding:28px;border-radius:26px;background:radial-gradient(circle at 75% 15%,rgba(191,151,73,.18),transparent 35%),linear-gradient(145deg,#080808,#151515);border:1px solid #8f7137;box-shadow:0 18px 50px rgba(0,0,0,.42)">
    <div style="text-align:center;color:#d8b86c;font-size:12px;font-weight:900;letter-spacing:3px">LIMITED 1-YEAR FOUNDING MEMBERSHIP</div>
    <h2 style="text-align:center;font-size:clamp(30px,6vw,52px);margin:10px 0 6px">What Bout Us™ Founders Club</h2>
    <p style="text-align:center;color:#c9c3b7;max-width:760px;margin:0 auto 24px;line-height:1.6">Be part of the original What Bout Us™ community with a one-year Founders Club membership and a distinctive virtual Black Card that separates Founding Members from standard members throughout the site.</p>

    <div style="max-width:760px;margin:0 auto 24px;aspect-ratio:1.65;border-radius:24px;padding:4%;position:relative;overflow:hidden;background:#050505;border:2px solid #c6a458;box-shadow:0 16px 42px rgba(0,0,0,.55),inset 0 0 0 2px #181818;color:#d9ba70">
      <div style="position:absolute;inset:0;background:repeating-linear-gradient(165deg,transparent 0 23px,rgba(209,175,91,.05) 24px 25px)"></div>
      <div style="position:relative;text-align:center;font-family:Georgia,serif;font-size:clamp(24px,5vw,48px);letter-spacing:4px">WHAT BOUT US</div>
      <div style="position:relative;text-align:center;font-size:clamp(10px,2vw,17px);letter-spacing:6px;margin-top:5px">FOUNDERS CLUB</div>
      <div style="position:relative;width:17%;aspect-ratio:1.25;border-radius:12px;background:linear-gradient(135deg,#f1d995,#9a762f);margin-top:5%;box-shadow:inset 0 0 0 2px rgba(0,0,0,.28)"></div>
      <div style="position:relative;width:100%;box-sizing:border-box;font-family:monospace;font-size:clamp(13px,4.2vw,36px);letter-spacing:clamp(0px,.35vw,3px);margin-top:5%;display:flex;justify-content:space-between;gap:1%;white-space:nowrap"><span>7249</span><span>6187</span><span>3521</span><span>7903</span></div>
      <div style="position:relative;display:flex;gap:8%;align-items:flex-end;margin-top:4%;font-size:clamp(9px,1.5vw,14px);letter-spacing:2px"><span>FOUNDING MEMBER</span><span>1-YEAR UNLIMITED ACCESS</span></div>
      <div style="position:absolute;right:6%;bottom:8%;width:13%;aspect-ratio:1;border:1px solid #c6a458;transform:rotate(30deg);display:flex;align-items:center;justify-content:center"><span style="transform:rotate(-30deg);font-family:Georgia,serif;font-size:clamp(18px,4vw,36px)">WB</span></div>
    </div>

    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;max-width:780px;margin:0 auto 24px">
      <div class="card" style="padding:16px"><b>Virtual Black Card</b><div class="sub">Exclusive Founding Member identity on the platform.</div></div>
      <div class="card" style="padding:16px"><b>12 Months Unlimited Access</b><div class="sub">Founders-level platform access for one full year from activation.</div></div>
      <div class="card" style="padding:16px"><b>Founder Recognition</b><div class="sub">Distinctive Founders Club status during the one-year membership term.</div></div>
    </div>

    <div style="text-align:center"><div style="font-size:42px;font-weight:900">$250</div><div class="sub" style="margin:4px 0 8px">One-Year Founding Membership</div><div style="display:inline-block;margin:0 0 16px;padding:9px 14px;border:1px solid #8f7137;border-radius:999px;color:#e5c77d;font-weight:900;font-size:12px;letter-spacing:1.3px">ALL SALES FINAL · NON-REFUNDABLE</div><br><a class="btn" href="/account" style="font-size:18px;padding:15px 28px">Create Account to Join</a><div style="max-width:760px;margin:14px auto 0;color:#aaa18f;font-size:11px;line-height:1.5">The $250 What Bout Us™ Founders Club membership provides 12 months of Founders access from activation. The purchase is final and non-refundable. The Founders Black Card is a virtual membership credential, not a bank, credit, debit, Visa, Mastercard, or other payment card.</div></div>
  </div>
</section>'''


def founders_home():
    html = _original_home()
    section = _founders_section()

    # Place the Founders Black Card immediately after the homepage
    # Clothing, Shoes & Accessories collection section.
    collection_anchor = 'WHAT BOUT US™ COLLECTION 01'
    anchor_pos = html.find(collection_anchor)
    if anchor_pos != -1:
        section_end = html.find('</section>', anchor_pos)
        if section_end != -1:
            insert_at = section_end + len('</section>')
            return html[:insert_at] + section + html[insert_at:]

    # Safe fallback if the collection markup changes later.
    marker = '<main class="shell">'
    if marker in html:
        return html.replace(marker, marker + section, 1)
    return section + html


base.home = founders_home



# Public search metadata; account and API routes remain excluded from indexing.
import json as _seo_json
import re as _seo_re
from html import escape as _seo_escape

_SEO_URL = 'https://www.whatboutus.com/'
_SEO_TITLE = 'What Bout Us™ | AI Companion & Virtual Friend Chat'
_SEO_DESCRIPTION = 'Find your AI companion among 32 virtual friends. Enjoy personalized chat, conversation memory and multilingual options. Plans for adults 21+ from $9.99/month.'
_SEO_IMAGE = _SEO_URL + 'brand-logo.svg?v=17'

def _seo_home():
    page = founders_home()
    # Replace existing metadata instead of adding a second conflicting Open Graph set.
    page = _seo_re.sub(r'<title>.*?</title>', '<title>' + _seo_escape(_SEO_TITLE) + '</title>', page, count=1, flags=_seo_re.I|_seo_re.S)
    page = _seo_re.sub(r"""<meta\b[^>]*(?:name|property)\s*=\s*["'](?:description|robots|og:[^"']+|twitter:[^"']+)["'][^>]*>""", '', page, flags=_seo_re.I)
    page = _seo_re.sub(r"""<link\b[^>]*rel\s*=\s*["']canonical["'][^>]*>""", '', page, flags=_seo_re.I)
    tags = [
        '<meta name="description" content="' + _seo_escape(_SEO_DESCRIPTION, quote=True) + '">',
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        '<link rel="canonical" href="' + _SEO_URL + '">',
    ]
    for key, value in {
        'og:type': 'website',
        'og:site_name': 'What Bout Us™',
        'og:title': _SEO_TITLE,
        'og:description': _SEO_DESCRIPTION,
        'og:url': _SEO_URL,
        'og:image': _SEO_IMAGE,
        'og:image:alt': 'What Bout Us AI Companions logo',
        'og:locale': 'en_US',
    }.items():
        tags.append('<meta property="' + key + '" content="' + _seo_escape(value, quote=True) + '">')
    for key, value in {
        'twitter:card': 'summary',
        'twitter:title': _SEO_TITLE,
        'twitter:description': _SEO_DESCRIPTION,
    }.items():
        tags.append('<meta name="' + key + '" content="' + _seo_escape(value, quote=True) + '">')
    schema = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': _SEO_URL + '#organization', 'name': 'What Bout Us', 'url': _SEO_URL, 'logo': _SEO_IMAGE},
        {'@type': 'WebSite', '@id': _SEO_URL + '#website', 'name': 'What Bout Us', 'url': _SEO_URL, 'description': _SEO_DESCRIPTION, 'inLanguage': 'en-US', 'publisher': {'@id': _SEO_URL + '#organization'}},
    ]}
    tags.append('<script type="application/ld+json">' + _seo_json.dumps(schema, ensure_ascii=False) + '</script>')
    page = page.replace('</head>', '\n'.join(tags) + '\n</head>', 1)
    # Original, visible answers to common AI companion search questions.
    faq = '''<section id="ai-companion-faq" style="max-width:980px;margin:26px auto;padding:0 18px">
  <div class="card" style="padding:24px">
    <h2>AI Companion Chat: Frequently Asked Questions</h2>
    <h3>What is an AI companion?</h3>
    <p class="sub">An AI companion is a digital conversation partner. What Bout Us offers 32 AI characters with different personalities for adults looking for a virtual friend, casual conversation or a new way to share interests.</p>
    <h3>Can my AI companion remember our conversations?</h3>
    <p class="sub">Conversation memory is included in our listed memberships to help build continuity across chats. AI memory may be imperfect.</p>
    <h3>Can I talk to an AI companion by voice?</h3>
    <p class="sub">Our Unlimited membership includes voice-ready conversations, and the monthly Plus plan includes text chat. Explore the <a href="/#companions">AI companion personalities</a> to get started.</p>
    <h3>Are there multilingual AI companions?</h3>
    <p class="sub">Our service offers conversation in multiple languages, so you can choose how you communicate.</p>
    <h3>How much does an AI companion membership cost?</h3>
    <p class="sub">Monthly Plus membership starts at $9.99, and monthly Unlimited membership is $14.99. What Bout Us is designed for adults aged 21 and older.</p>
    <p class="sub">AI companions are not people, therapists or emergency services. They are intended to complement, not replace, human relationships and professional care.</p>
    <a class="btn" href="/#companions">Meet the AI Companions</a>
  </div>
</section>'''
    if '</main>' in page:
        pos = page.rfind('</main>')
        return page[:pos] + faq + page[pos:]
    return page.replace('</body>', faq + '</body>', 1)

base.home = _seo_home

class Handler(live.Handler):
    def do_GET(self):
        path = urlparse(self.path).path
        from urllib.parse import parse_qs
        import os
        if path == '/checkout' and parse_qs(urlparse(self.path).query).get('plan', [''])[0] == 'plus':
            target = os.environ.get('SQUARE_PLUS_URL', '').strip()
            if target:
                self.send_response(302)
                self.send_header('Location', target)
                self.send_header('Cache-Control', 'no-store')
                self.end_headers()
                return
        if path in ('/robots.txt', '/sitemap.xml'):
            if path == '/robots.txt':
                body = 'User-agent: *\\nDisallow: /account\\nDisallow: /api/\\nDisallow: /admin\\nDisallow: /profile\\nSitemap: https://www.whatboutus.com/sitemap.xml\\n'
                mime = 'text/plain; charset=utf-8'
            else:
                body = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://www.whatboutus.com/</loc></url></urlset>'
                mime = 'application/xml; charset=utf-8'
            data = body.encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        return super().do_GET()

    def end_headers(self):
        if urlparse(self.path).path not in ('/', '/robots.txt', '/sitemap.xml', '/brand-logo.svg', '/brand-logo', '/brand-logo.jpg', '/brand-logo.png', '/favicon.ico'):
            self.send_header('X-Robots-Tag', 'noindex, nofollow')
        return super().end_headers()



if __name__ == '__main__':
    print('WBU_FOUNDERS_CLUB homepage offer enabled', flush=True)
    ThreadingHTTPServer(('0.0.0.0', base.PORT), Handler).serve_forever()
