import json
import re
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup


class JobURLService:

    USER_AGENT = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )

    @staticmethod
    def validate_url(url: str) -> None:
        parsed = urlparse(url)

        if parsed.scheme not in {"http", "https"}:
            raise ValueError("Invalid job URL.")

        if not parsed.netloc:
            raise ValueError("Invalid job URL.")

    @staticmethod
    def clean_text(text: str) -> str:
        if not text:
            return ""

        text = re.sub(r"\s+", " ", str(text))
        return text.strip()

    @classmethod
    def _find_job_posting(cls, data):
        """
        Recursively search JSON-LD data for a JobPosting object.
        """

        if isinstance(data, dict):

            if data.get("@type") == "JobPosting":
                return data

            graph = data.get("@graph")

            if isinstance(graph, list):
                for item in graph:
                    result = cls._find_job_posting(item)

                    if result:
                        return result

            for value in data.values():
                if isinstance(value, (dict, list)):
                    result = cls._find_job_posting(value)

                    if result:
                        return result

        elif isinstance(data, list):

            for item in data:
                result = cls._find_job_posting(item)

                if result:
                    return result

        return None

    @classmethod
    def _extract_json_ld(cls, soup: BeautifulSoup) -> dict:
        """
        Extract JobPosting information from JSON-LD.
        """

        result = {
            "title": None,
            "company": None,
            "description": None,
        }

        scripts = soup.find_all(
            "script",
            type="application/ld+json",
        )

        for script in scripts:

            raw_data = (
                script.string
                or script.get_text()
            )

            if not raw_data:
                continue

            try:
                data = json.loads(raw_data)

            except Exception:
                continue

            job_posting = cls._find_job_posting(data)

            if not job_posting:
                continue

            title = job_posting.get("title")

            description = job_posting.get(
                "description"
            )

            organization = job_posting.get(
                "hiringOrganization"
            )

            company = None

            if isinstance(organization, dict):
                company = organization.get("name")

            elif isinstance(organization, str):
                company = organization

            if title:
                result["title"] = cls.clean_text(
                    title
                )

            if description:
                result["description"] = cls.clean_text(
                    BeautifulSoup(
                        str(description),
                        "html.parser",
                    ).get_text(
                        separator=" ",
                        strip=True,
                    )
                )

            if company:
                result["company"] = cls.clean_text(
                    company
                )

            break

        return result

    @classmethod
    def _extract_html_fallback(
        cls,
        soup: BeautifulSoup,
    ) -> dict:
        """
        Fallback extraction when JSON-LD is unavailable.
        """

        title = None
        description = None
        company = None

        # Title
        if soup.find("h1"):
            title = cls.clean_text(
                soup.find("h1").get_text(
                    separator=" ",
                    strip=True,
                )
            )

        elif soup.title:
            title = cls.clean_text(
                soup.title.get_text()
            )

        # Try common company metadata
        company_selectors = [
            '[itemprop="hiringOrganization"]',
            '[itemprop="name"]',
            '[class*="company"]',
            '[class*="employer"]',
        ]

        for selector in company_selectors:

            element = soup.select_one(selector)

            if not element:
                continue

            text = cls.clean_text(
                element.get_text(
                    separator=" ",
                    strip=True,
                )
            )

            if text and len(text) < 200:
                company = text
                break

        # Remove irrelevant page elements
        for tag in soup(
            [
                "script",
                "style",
                "noscript",
                "svg",
                "nav",
                "footer",
                "header",
                "form",
            ]
        ):
            tag.decompose()

        # Prefer main/article
        main = (
            soup.find("main")
            or soup.find("article")
            or soup.body
            or soup
        )

        page_text = cls.clean_text(
            main.get_text(
                separator=" ",
                strip=True,
            )
        )

        if page_text:
            description = page_text

        return {
            "title": title,
            "company": company,
            "description": description,
        }

    @classmethod
    def extract_from_html(
        cls,
        html: str,
    ) -> dict:

        soup = BeautifulSoup(
            html,
            "html.parser",
        )

        
        # 1. Try JobPosting JSON-LD

        json_ld_result = cls._extract_json_ld(
            soup
        )

        title = json_ld_result.get("title")
        company = json_ld_result.get("company")
        description = json_ld_result.get(
            "description"
        )

         
        # 2. HTML fallback

        html_result = cls._extract_html_fallback(
            soup
        )

        if not title:
            title = html_result.get("title")

        if not company:
            company = html_result.get("company")

        if not description:
            description = html_result.get(
                "description"
            )
 
        # 3. Final cleanup
        

        title = cls.clean_text(title)

        company = cls.clean_text(company)

        description = cls.clean_text(
            description
        )

        if not title:
            title = "Job opportunity"

        return {
            "title": title,
            "company": company or None,
            "description": description,
        }

    @classmethod
    def fetch_job_description(
        cls,
        url: str,
    ) -> dict:

        cls.validate_url(url)

        try:
            response = requests.get(
                url,
                headers={
                    "User-Agent": cls.USER_AGENT,
                    "Accept": (
                        "text/html,"
                        "application/xhtml+xml,"
                        "application/xml;q=0.9,"
                        "image/avif,image/webp,"
                        "*/*;q=0.8"
                    ),
                    "Accept-Language": (
                        "en-US,en;q=0.9"
                    ),
                    "Connection": "keep-alive",
                },
                timeout=20,
                allow_redirects=True,
            )

            response.raise_for_status()

        except requests.RequestException as exc:
            raise ValueError(
                "Could not access the job posting URL."
            ) from exc

        content_type = (
            response.headers.get(
                "content-type",
                "",
            )
            .lower()
        )

        if (
            "text/html" not in content_type
            and "application/xhtml+xml"
            not in content_type
        ):
            raise ValueError(
                "The URL did not return an HTML job posting."
            )

        result = cls.extract_from_html(
            response.text
        )

        description = result.get(
            "description"
        ) or ""

        if len(description) < 300:
            raise ValueError(
                "Job description could not be extracted "
                "from this URL."
            )

        return result