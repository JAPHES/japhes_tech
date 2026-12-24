import json
import re
from xml.etree import ElementTree

from django.contrib.staticfiles import finders
from django.test import SimpleTestCase, override_settings
from django.urls import reverse

from .services import SERVICES


class SeoTests(SimpleTestCase):
    request_options = {"HTTP_HOST": "localhost"}

    def test_cv_download_is_temporarily_unavailable(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Download CV")
        self.assertIsNone(finders.find("techie/assets/cv/Japhes_Murithi.pdf"))

    def test_home_has_search_and_social_metadata(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "<title>Japhes Murithi | Full-Stack Developer &amp; Community Builder</title>",
            html=True,
        )
        self.assertContains(
            response,
            '<link rel="canonical" href="https://japhes.secora.dev/">',
            html=True,
        )
        self.assertContains(response, 'name="robots" content="index, follow, max-image-preview:large"')
        self.assertNotContains(response, 'name="keywords"')

        structured_data = self._structured_data(response.content.decode())
        graph_types = {node["@type"] for node in structured_data["@graph"]}
        self.assertTrue({"ProfilePage", "Person", "WebSite", "Service"}.issubset(graph_types))

        person = next(node for node in structured_data["@graph"] if node["@type"] == "Person")
        self.assertEqual(person["name"], "Japhes Murithi")
        self.assertEqual(person["alternateName"], "Japhes")
        self.assertEqual(person["givenName"], "Japhes")
        self.assertEqual(person["familyName"], "Murithi")
        self.assertEqual(person["url"], "https://japhes.secora.dev/")
        self.assertIn("https://medium.com/@japhesmurithi", person["sameAs"])
        self.assertEqual(len(person["affiliation"]), 5)
        self.assertIn("community builder", person["description"])

        website = next(node for node in structured_data["@graph"] if node["@type"] == "WebSite")
        self.assertIn("Japhes Murithi Portfolio", website["alternateName"])

    def test_about_uses_coding_workspace_image(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'alt="Developer workspace with code displayed across two monitors"',
        )
        self.assertContains(response, "Building Practical Solutions")
        self.assertContains(
            response,
            "Building practical technology and stronger communities.",
        )
        self.assertContains(response, "full-stack developer, community builder, and aspiring entrepreneur")
        self.assertContains(response, "technology, innovation, and entrepreneurship")
        self.assertContains(response, "Full-Stack Development")
        self.assertContains(response, "Community Building")
        self.assertRegex(
            content,
            r"/static/techie/assets/img/about-coding-workspace(?:\.[0-9a-f]+)?\.png",
        )

    def test_home_omits_unused_frontend_dependencies(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)

        self.assertEqual(response.status_code, 200)
        for unused_dependency in (
            "glightbox",
            "imagesloaded",
            "isotope-layout",
            "swiper",
            "waypoints",
        ):
            self.assertNotContains(response, unused_dependency)

    def test_navigation_links_to_resume_and_highlights_hiring_cta(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<a href="#resume">Resume</a>', html=True)
        self.assertContains(
            response,
            '<a href="#contact" class="nav-hire">Hire Japhes!</a>',
            html=True,
        )

    def test_home_features_affordable_housing_collaboration(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Affordable Housing Price Estimator")
        self.assertContains(response, "AI model trained by data analyst Clinton Munene")
        self.assertContains(response, "dashboard and web application built by Japhes Murithi")
        self.assertContains(response, "Need a data analyst?")
        self.assertContains(response, 'href="https://clinton-analyst.web.app/"')
        self.assertContains(response, "Explore Clinton Munene's portfolio")
        self.assertNotContains(response, "clintonmunene2000@gmail.com")
        self.assertContains(
            response,
            "https://affordable-housing-price-estimator.vercel.app/",
        )
        self.assertContains(
            response,
            "https://github.com/JAPHES/Affordable-housing-price-estimator",
        )
        self.assertRegex(
            response.content.decode(),
            r"/static/techie/assets/img/portfolio/affordable-housing-estimator(?:\.[0-9a-f]+)?\.png",
        )

    def test_home_features_tsavo_website_before_management_system(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        first_card = content.split('class="card project-card ', 1)[1].split("</article>", 1)[0]
        self.assertIn("Tsavo Innovation &amp; Incubation Hub Website", first_card)
        self.assertIn('href="https://ttu.ac.ke/tiih/"', first_card)
        self.assertRegex(first_card, r"/portfolio/tiih-website(?:\.[0-9a-f]+)?\.png")
        self.assertContains(response, "Tsavo Innovation &amp; Incubation Hub Management System")
        self.assertContains(response, "planned hub visits")
        self.assertContains(response, "administrator-controlled admission")
        self.assertContains(response, 'href="https://tsavohub.secora.dev/"')
        self.assertContains(response, 'href="https://github.com/JAPHES/tsavomgt_hub"')
        self.assertRegex(
            content,
            r"/static/techie/assets/img/portfolio/tsavo-hub-management(?:\.[0-9a-f]+)?\.png",
        )
        self.assertLess(
            content.index("Tsavo Innovation &amp; Incubation Hub Management System"),
            content.index("Sports Predictor"),
        )

    def test_home_features_ecofem_after_sports_predictor(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "EcoFem")
        self.assertContains(response, "biodegradable sanitary pad prototypes")
        self.assertContains(response, 'href="https://ecofem.secora.dev/"')
        self.assertContains(response, 'href="https://github.com/JAPHES/Ecofem"')
        self.assertRegex(
            content,
            r"/static/techie/assets/img/portfolio/ecofem(?:\.[0-9a-f]+)?\.png",
        )
        self.assertLess(content.index("Sports Predictor"), content.index("EcoFem"))
        self.assertLess(content.index("EcoFem"), content.index("Task Manager Platform"))

    def test_universal_partnership_project_uses_current_live_url(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertRegex(
            content,
            r'(?s)Universal Partnership Association.*?href="https://jaredetaba\.secora\.dev/"',
        )
        self.assertNotContains(response, "https://uppaweb-production.up.railway.app/")

    def test_projects_share_a_consistent_responsive_card_layout(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)
        projects = response.content.decode().split('<section id="projects"', 1)[1].split('</section>', 1)[0]

        self.assertEqual(projects.count('class="col-lg-4 col-md-6"'), 12)
        self.assertEqual(projects.count('class="card project-card h-100 border-0 shadow-sm"'), 12)
        self.assertNotIn("project-featured", projects)
        self.assertNotIn("project-spotlight", projects)

    def test_service_card_navigation_is_temporarily_hidden(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'class="service-link"')
        self.assertNotContains(response, "View service")
        self.assertNotContains(response, "<h3><a href=")

        for service_slug in (
            "web-application-development",
            "ui-ux-design",
            "mentorship-training",
            "backend-api-development",
            "iot-projects",
        ):
            self.assertContains(response, f"service-item--{service_slug}", count=1)

    def test_resume_includes_aws_leadership_and_completed_alx_course(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "AWS Student Builder Group Leader")
        self.assertContains(response, "Amazon Web Services (AWS) · Taita Taveta University")
        self.assertContains(response, "AWS Skill Builder learning paths")
        self.assertContains(response, "student project showcases")
        self.assertContains(response, "February 2026 - September 2026")
        self.assertContains(response, 'class="resume-column-content"', count=2)
        self.assertContains(response, 'class="resume-toggle"', count=2)
        self.assertContains(response, 'aria-expanded="false"', count=2)

    def test_resume_includes_bizoach_ambassador_role_and_website_link(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "BIZOACH Campus Ambassador")
        self.assertContains(response, "September 2026 - Present")
        self.assertContains(response, "Representing BIZOACH on campus and helping grow a community")
        self.assertContains(response, "Building and growing the BIZOACH campus community.")
        self.assertContains(response, "entrepreneurship and business-building opportunities")
        self.assertContains(response, "Build with Intelligence")
        self.assertContains(response, "Visit BIZOACH")
        self.assertNotContains(response, "BIZOACH is Now Live for Early Access!")
        self.assertNotContains(response, "Have a business or an idea? Experience BIZOACH")
        self.assertNotContains(response, "Early Access Code")
        self.assertNotContains(response, "FOUNDERS-PATHWAY-2026")
        self.assertNotContains(response, "Copy code")
        self.assertContains(response, 'href="https://www.bizoach.com"')
        self.assertNotContains(response, "Join BIZOACH Waitlist")
        self.assertNotContains(response, "BIZOACH community and waitlist")
        self.assertRegex(
            content,
            r'href="https://www\.bizoach\.com"[^>]+target="_blank"[^>]+rel="noopener noreferrer"',
        )
        self.assertLess(
            content.index("BIZOACH Campus Ambassador"),
            content.index("<h4>Organizer</h4>"),
        )

    def test_resume_includes_educloud_academy_ambassador_role(self):
        response = self.client.get(reverse("techie:home"), **self.request_options)
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "<h4>Ambassador</h4>", html=True)
        self.assertContains(response, "<em>Educloud Academy</em>", html=True)
        self.assertRegex(
            content,
            r"(?s)<h4>Ambassador</h4>.*?<em>Educloud Academy</em>.*?<h5>2026 - Present</h5>",
        )
        self.assertContains(response, "Promoting Cloud and AI learning opportunities")
        self.assertContains(response, "help students develop practical technology skills")
        self.assertContains(response, "a wider community of young technology builders")
        self.assertLess(
            content.index("<h4>Organizer</h4>"),
            content.index("<em>Educloud Academy</em>"),
        )
        self.assertLess(
            content.index("<em>Educloud Academy</em>"),
            content.index("<h4>AWS Student Builder Group Leader</h4>"),
        )

    def test_each_service_has_unique_metadata_content_and_structured_data(self):
        titles = set()
        descriptions = set()

        for service in SERVICES:
            with self.subTest(service=service["slug"]):
                path = reverse("techie:service_detail", args=[service["slug"]])
                response = self.client.get(path, **self.request_options)
                html = response.content.decode()
                canonical_url = f"https://japhes.secora.dev{path}"

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, f"<title>{service['page_title']}</title>", html=True)
                self.assertContains(response, f'<link rel="canonical" href="{canonical_url}">', html=True)
                self.assertContains(response, f"<h1>{service['name']}</h1>", html=True)
                self.assertContains(response, service["ideal_for"])
                self.assertNotContains(response, 'name="keywords"')

                structured_data = self._structured_data(html)
                service_node = next(
                    node for node in structured_data["@graph"] if node["@type"] == "Service"
                )
                self.assertEqual(service_node["url"], canonical_url)
                self.assertEqual(service_node["provider"]["name"], "Japhes Murithi")
                self.assertEqual(service_node["provider"]["alternateName"], "Japhes")
                self.assertEqual(service_node["provider"]["givenName"], "Japhes")
                self.assertEqual(service_node["provider"]["familyName"], "Murithi")

                titles.add(service["page_title"])
                descriptions.add(service["meta_description"])

        self.assertEqual(len(titles), len(SERVICES))
        self.assertEqual(len(descriptions), len(SERVICES))

    def test_sitemap_contains_only_canonical_public_urls(self):
        response = self.client.get(reverse("techie:sitemap"), **self.request_options)
        root = ElementTree.fromstring(response.content)
        namespace = {"sitemap": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locations = {
            element.text for element in root.findall("sitemap:url/sitemap:loc", namespace)
        }
        expected_locations = {"https://japhes.secora.dev/", "https://japhes.secora.dev/events/"}
        expected_locations.update(
            f"https://japhes.secora.dev{reverse('techie:service_detail', args=[service['slug']])}"
            for service in SERVICES
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(locations, expected_locations)
        self.assertNotIn("https://japhes.secora.dev/service-details/", locations)

    def test_events_page_documents_induction_and_is_linked_from_home(self):
        events_url = reverse("techie:events")
        home = self.client.get(reverse("techie:home"), **self.request_options)
        response = self.client.get(events_url, **self.request_options)

        self.assertContains(home, f'<a href="{events_url}">Events &amp; Articles</a>', html=True)
        self.assertContains(response, "<h1>Events &amp; Articles</h1>", html=True)
        self.assertContains(response, '<link rel="canonical" href="https://japhes.secora.dev/events/">', html=True)
        graph = self._structured_data(response.content.decode())["@graph"]
        collection = next(node for node in graph if node["@type"] == "CollectionPage")
        self.assertEqual(collection["author"]["@id"], "https://japhes.secora.dev/#person")
        articles = next(node for node in graph if node["@type"] == "ItemList")
        self.assertEqual(len(articles["itemListElement"]), 4)
        self.assertContains(response, "GDG on Campus TTU Induction 2026")
        self.assertContains(response, '<time datetime="2026-09-19">19 September 2026</time>', html=True)
        self.assertContains(response, "Chapter Lead and Organizer")
        self.assertNotContains(response, '<dd>57</dd>', html=True)
        self.assertNotContains(response, "Official event page")
        self.assertContains(response, '<dd>47</dd>', html=True)
        self.assertContains(response, '<dd>17</dd>', html=True)
        self.assertContains(response, "Read article on Medium")
        self.assertContains(response, "https://medium.com/@japhesmurithi/welcoming-new-members-google-developers-group-on-campus-taita-taveta-university-induction-2026-6249592e49cc")
        self.assertRegex(response.content.decode(), r'/static/techie/assets/img/events/gdg-ttu-induction-2026(?:\.[0-9a-f]+)?\.jpeg')

    def test_all_four_event_recaps_have_links_and_filter_topics(self):
        response = self.client.get(reverse("techie:events"), **self.request_options)
        html = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'class="event-entry"', count=4)
        self.assertContains(response, 'class="event-details"', count=4)
        self.assertContains(response, 'class="event-outcome"', count=2)
        self.assertContains(response, '<dd>35</dd>', count=2, html=True)
        self.assertContains(response, "Skill Builder activations")
        self.assertContains(response, "AWS Student Builder Group &amp; BIZOACH")
        self.assertContains(response, "Co-organizer, Notion / AWS Session Lead, and BIZOACH Onboarding")
        for article_id, event_date, image_slug in (
            ("cdac7da3e450", "2026-11-07", "aws-first-workshop-2026"),
            ("5f87cf72f9f5", "2026-11-21", "moringa-cybersecurity-2026"),
            ("1e1020bc298a", "2026-12-12", "semester-tech-meetup-2026"),
        ):
            with self.subTest(article_id=article_id):
                self.assertRegex(html, rf'href="https://medium\.com/@japhesmurithi/[^"]+{article_id}" target="_blank" rel="noopener noreferrer"')
                self.assertContains(response, f'datetime="{event_date}"')
                self.assertRegex(html, rf'/static/techie/assets/img/events/{image_slug}(?:\.[0-9a-f]+)?\.jpeg')
        self.assertContains(response, 'data-topic="cloud"')
        self.assertContains(response, 'data-topic="cybersecurity"')
        self.assertContains(response, 'data-topic="community"')
        self.assertContains(response, 'data-topic="entrepreneurship"')
        positions = [html.index(f'id="{slug}"') for slug in (
            "semester-tech-meetup-2026", "moringa-cybersecurity-2026",
            "aws-first-workshop-2026", "gdg-ttu-induction-2026",
        )]
        self.assertEqual(positions, sorted(positions))

    def test_robots_file_points_to_the_canonical_sitemap(self):
        response = self.client.get(reverse("techie:robots_txt"), **self.request_options)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/plain")
        self.assertContains(response, "User-agent: *")
        self.assertContains(response, "Allow: /")
        self.assertContains(response, "Sitemap: https://japhes.secora.dev/sitemap.xml")

    def test_legacy_service_url_redirects_and_unknown_service_is_not_found(self):
        legacy_response = self.client.get(
            reverse("techie:service_details"), **self.request_options
        )
        missing_response = self.client.get(
            reverse("techie:service_detail", args=["unknown-service"]),
            **self.request_options,
        )

        self.assertRedirects(
            legacy_response,
            reverse("techie:service_detail", args=["web-application-development"]),
            status_code=301,
            fetch_redirect_response=False,
        )
        self.assertEqual(missing_response.status_code, 404)

    def test_legacy_placeholder_urls_redirect_to_relevant_home_sections(self):
        destinations = {
            "techie:portfolio_details": "/#projects",
            "techie:starter_page": "/#about",
        }

        for route_name, destination in destinations.items():
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name), **self.request_options)

                self.assertEqual(response.status_code, 301)
                self.assertEqual(response["Location"], destination)

    @override_settings(
        DEBUG=False,
        ALLOWED_HOSTS=["japhestech.vercel.app", "japhes.secora.dev"],
    )
    def test_production_alias_redirects_to_canonical_domain(self):
        alias_response = self.client.get(
            "/services/iot-projects/?source=vercel",
            HTTP_HOST="japhestech.vercel.app",
        )
        canonical_response = self.client.get("/", HTTP_HOST="japhes.secora.dev")

        self.assertEqual(alias_response.status_code, 301)
        self.assertEqual(
            alias_response["Location"],
            "https://japhes.secora.dev/services/iot-projects/?source=vercel",
        )
        self.assertEqual(canonical_response.status_code, 200)

    @staticmethod
    def _structured_data(html):
        match = re.search(
            r'<script type="application/ld\+json">\s*(.*?)\s*</script>',
            html,
            re.DOTALL,
        )
        if match is None:
            raise AssertionError("No JSON-LD structured data was found")
        return json.loads(match.group(1))
