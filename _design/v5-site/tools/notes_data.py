"""The one blog ("Notes") shared by both sides of the site.

Every post is tagged "music" or "computers". The existing posts in _posts are all about computers
and keep their current URLs (/YYYY/MM/DD/slug/). The music posts are drafts still to be written;
their dates are placeholders.
"""
MUSIC_POSTS = [
    {"date": "[Date]", "title": "Why the viola should be in a different clef",
     "excerpt": "[One line: the outrageous idea, in brief.]", "url": "#", "tag": "music"},
    {"date": "[Date]", "title": "Every Golden Scale",
     "excerpt": "An iPad and iPhone app that plays scales and arpeggios along with you, for intonation practice. "
                "<a href='https://apps.apple.com/us/app/every-golden-scale/id6804267323'>App Store</a>.",
     "url": "#", "tag": "music"},
]
TAG_LABEL = {"music": "Music", "computers": "Computers"}
