from .kroncode import content
from .kronflow import content as kronflow_content
from .kronplan import content as kronplan_content

PRODUCTS = {
    "kroncode": {
        "name": "KronCode",
        "repo": "Blandskron/KronCode",
        "content": content,
        # Añadir únicamente fichas oficiales verificadas (nombre y URL HTTPS).
        "stores": {},
    },
    "kronflow": {
        "name": "KronFlow",
        "repo": "Blandskron/KronFlow",
        "content": kronflow_content,
        "stores": {},
    },
    "kronplan": {
        "name": "KronPlan",
        "repo": "Blandskron/KronPlan",
        "content": kronplan_content,
        "stores": {},
    },
}
LANGUAGES = {"es": "", "en": "en/"}


def pages():
    for slug, product in PRODUCTS.items():
        for lang, prefix in LANGUAGES.items():
            for section in product["content"](lang):
                path = prefix + slug + ("/" + section if section else "")
                yield path, dict(slug=slug, lang=lang, section=section)
