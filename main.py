
from utils.auth import openai_auth
from utils.llms import create_brochure, stream_brochure

openai_auth()

SITE_TITLE = "Next.js"
SITE_URL = "https://nextjs.org"

# Create a brochure (non-streaming)
create_brochure(SITE_TITLE, SITE_URL)


# Stream the brochure creation
# stream_brochure(SITE_TITLE, SITE_URL)
