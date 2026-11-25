import reflex as rx
from pythonweb import constants as const

# COMUN

def lang():
    return rx.script("document.documentElement.lang='en'")

common_meta = [
    {"name": "theme-color", "content": "#141414"},
    {"name": "robots", "content": "index, follow"},
    {"property": "og:type", "content": "website"},
    {"property": "og:site_name", "content": "Iker Echeverria - Software Engineer"},
    {"property": "og:image", "content": const.PREVIEW_IMAGE_URL},
    {"name": "twitter:card", "content": "summary_large_image"},
    {"name": "twitter:image", "content": const.PREVIEW_IMAGE_URL},
]

# INDEX

index_title = "Iker Echeverria - Software Engineer"
index_description = "Portfolio of Iker Echeverria, a software engineer with experience in web development, machine learning, and data analysis."

index_meta = [
    *common_meta,
    {"property": "og:url", "content": const.INDEX_URL},
    {"property": "og:title", "content": index_title},
    {"property": "og:description", "content": index_description},
    {"name": "twitter:title", "content": index_title},
    {"name": "twitter:description", "content": index_description},
]

# PROJECTS

projects_title = "Iker Echeverria - Projects"
projects_description = "A collection of projects by Iker Echeverria, showcasing his work in web development, data analysis and AI."

projects_meta = [
    *common_meta,
    {"property": "og:url", "content": const.PROJECTS_URL},
    {"property": "og:title", "content": projects_title},
    {"property": "og:description", "content": projects_description},
    {"name": "twitter:title", "content": projects_title},
    {"name": "twitter:description", "content": projects_description},
]
