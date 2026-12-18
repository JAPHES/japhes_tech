from datetime import date


EVENTS = (
    {
        "slug": "gdg-ttu-induction-2026",
        "title": "GDG on Campus TTU Induction 2026",
        "date": date(2026, 9, 19),
        "topics": ("community",),
        "community": "Google Developer Groups on Campus",
        "location": "Taita Taveta University, Voi, Kenya",
        "role": "Incoming Chapter Lead and Organizer",
        "image": "techie/assets/img/events/gdg-ttu-induction-2026.jpeg",
        "image_width": 1024,
        "image_height": 768,
        "image_alt": "Students and organizers gathered outside Taita Taveta University during the GDG on Campus induction",
        "image_caption": "The GDG on Campus TTU induction group photo, from my event recap.",
        "summary": (
            "I helped welcome first-year and continuing students to our developer community "
            "and introduced the 2026/2027 Core Team. The induction gave students a clear "
            "starting point for getting involved in GDG, finding collaborators, and growing "
            "their technical skills throughout the academic year."
        ),
        "highlights": (
            "Introduced GDG membership and opportunities for peer learning.",
            "Introduced the Core Team and the support available from each lead.",
            "Discussed future activities and helped interested students join the chapter.",
        ),
        "impact": (
            {"value": 57, "label": "Registrations"},
            {"value": 47, "label": "Students attended"},
            {"value": 17, "label": "New members"},
        ),
        "acknowledgement": (
            "Hosted in partnership with Notion, with support from Dr. Mwakio Mwagandi, "
            "the Tsavo Innovation and Incubation Hub, and our Core Team."
        ),
        "article_url": "https://medium.com/@japhesmurithi/welcoming-new-members-google-developers-group-on-campus-taita-taveta-university-induction-2026-6249592e49cc",
        "article_published": date(2026, 12, 2),
        "event_url": "https://gdg.community.dev/events/details/google-gdg-on-campus-taita-taveta-university-voi-kenya-presents-gdg-on-campus-ttu-induction-2026/",
    },
    {
        "slug": "aws-first-workshop-2026",
        "title": "Getting Started with Cloud Computing & AWS",
        "date": date(2026, 11, 7),
        "topics": ("cloud",),
        "community": "AWS Student Builder Group",
        "location": "Taita Taveta University, Voi, Kenya",
        "role": "Workshop Host and AWS Student Builder Group Leader",
        "image": "techie/assets/img/events/aws-first-workshop-2026.jpeg",
        "image_width": 1024,
        "image_height": 461,
        "image_alt": "Students working on laptops during the first AWS Student Builder Group workshop at Taita Taveta University",
        "image_caption": "Students learning together during our first AWS workshop.",
        "summary": (
            "I hosted our first AWS workshop to help beginners understand cloud computing, "
            "explore AWS services, and find a practical learning path. Every attendee activated "
            "an annual AWS Skill Builder subscription."
        ),
        "highlights": (
            "Explained cloud fundamentals and introduced essential AWS services.",
            "Guided students toward self-paced courses and practical cloud labs.",
            "Introduced Educloud Academy for project-based learning and BIZOACH for developing business ideas.",
        ),
        "impact": (
            {"value": 35, "label": "Students attended"},
            {"value": 35, "label": "Skill Builder activations"},
        ),
        "acknowledgement": (
            "Organized with Francis Kalama, Musimba, and Owen Murithi, with learning "
            "resources from AWS and support from Taita Taveta University."
        ),
        "article_url": "https://medium.com/@japhesmurithi/learning-cloud-computing-by-leading-my-first-aws-workshop-at-taita-taveta-university-cdac7da3e450",
        "article_published": date(2026, 12, 4),
    },
    {
        "slug": "moringa-cybersecurity-2026",
        "title": "Think Like an Attacker: Cybersecurity Workshop",
        "date": date(2026, 11, 21),
        "topics": ("cybersecurity", "community"),
        "community": "GDG on Campus TTU × Moringa School",
        "location": "Taita Taveta University, Voi, Kenya",
        "role": "GDG on Campus Organizer",
        "image": "techie/assets/img/events/moringa-cybersecurity-2026.jpeg",
        "image_width": 1024,
        "image_height": 768,
        "image_alt": "Workshop participants and the Moringa School team outside Taita Taveta University between Moringa banners",
        "image_caption": "The Moringa School team and students at our campus cybersecurity workshop.",
        "summary": (
            "I helped bring Moringa School practitioners to campus for an introduction to "
            "ethical penetration testing. The session emphasized authorized testing, "
            "clear findings, and safe ways for students to continue practicing."
        ),
        "outcome": "Students learned why testing boundaries, useful security reports, and isolated practice labs matter.",
        "highlights": (
            "Francis Kipchumba explained how permission and scope guide ethical security testing.",
            "Explored how to record findings so other people can understand and resolve security weaknesses.",
            "Discussed isolated home labs and received presentation materials for further study.",
        ),
        "acknowledgement": (
            "With thanks to Francis Kipchumba, Adylyn Okubasu, Steve Ochieeng, Dr. Mwakio Mwagandi, "
            "the Tsavo Innovation and Incubation Hub, and the student organizing team."
        ),
        "article_url": "https://medium.com/@japhesmurithi/think-like-an-attacker-what-we-learned-at-our-moringa-school-cybersecurity-workshop-5f87cf72f9f5",
        "article_published": date(2026, 12, 15),
    },
    {
        "slug": "semester-tech-meetup-2026",
        "title": "From Ideas to the Cloud: End-of-Semester Tech Meetup",
        "date": date(2026, 12, 12),
        "topics": ("cloud", "community", "entrepreneurship"),
        "community": "GDG on Campus TTU × AWS Student Builder Group",
        "location": "Taita Taveta University, Voi, Kenya",
        "role": "Co-organizer and Notion / AWS Session Lead",
        "image": "techie/assets/img/events/semester-tech-meetup-2026.jpeg",
        "image_width": 1024,
        "image_height": 683,
        "image_alt": "Students and organizers posing with the Student Builder Group banner outside Taita Taveta University",
        "image_caption": "The campus technology community at our end-of-semester meetup.",
        "summary": (
            "We closed the semester by connecting student ideas with entrepreneurship, "
            "project demonstrations, and cloud computing. I led sessions on organizing "
            "projects with Notion and using Amazon EC2 and S3 in practice."
        ),
        "outcome": "Students explored project planning, heard a founder's perspective, and saw how web applications use cloud storage and servers.",
        "highlights": (
            "Demonstrated Notion workspaces for planning ideas, notes, and project tasks.",
            "Joseph Okumu shared his Lisanga Connect founder journey, and Owen Murithi and Linus Mutethia demonstrated their projects.",
            "Walked through uploading files to Amazon S3 and launching an Amazon EC2 instance, alongside an introduction to BIZOACH.",
        ),
        "acknowledgement": (
            "Supported by Alice Wache, Dr. Mwakio Mwagandi, Octor, the GDG on Campus team, "
            "AWS Student Builder Group, Notion, BIZOACH, and Educloud Academy."
        ),
        "article_url": "https://medium.com/@japhesmurithi/from-ideas-to-the-cloud-how-we-closed-the-semester-at-taita-taveta-university-1e1020bc298a",
        "article_published": date(2026, 12, 15),
    },
)

EVENT_TOPICS = (
    ("cloud", "Cloud & AWS"),
    ("cybersecurity", "Cybersecurity"),
    ("community", "Community"),
    ("entrepreneurship", "Entrepreneurship"),
)
