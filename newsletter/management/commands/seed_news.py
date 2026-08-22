from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from newsletter.models import Category, Post

CATEGORIES = {
    'Community': 'fa-solid fa-house',
    'Education': 'fa-solid fa-book',
    'Technology': 'fa-solid fa-laptop',
    'Events': 'fa-solid fa-champagne-glasses',
    'Announcements': 'fa-solid fa-bullhorn',
    'Lifestyle': 'fa-solid fa-leaf',
    'Opinion': 'fa-solid fa-comments',
    'Development': 'fa-solid fa-code',
}

POSTS = [
    ('Community', 'Anambra Police Chief Summons Area Commanders After Onitsha Shooting', 'The Anambra State police command has ordered senior officers in the Onitsha area to review security arrangements following a recent shooting incident.', 'The Anambra State Police Command has taken steps to review security arrangements in Onitsha following a recent shooting incident around the River Niger Head Bridge.\n\nThe state police leadership summoned area commanders and Divisional Police Officers for a briefing and review of the incident. The move reflects growing attention to security around major transport corridors and densely populated commercial areas.\n\nFor residents and businesses, incidents around major bridges and transport routes can have a significant effect on movement, trade and public confidence.\n\nSource: Premium Times, August 21, 2026.', True),
    ('Community', 'NDDC Begins Talks on Staff Welfare and Working Conditions', 'The Niger Delta Development Commission has begun negotiations aimed at reviewing the welfare and conditions of service of its employees.', 'The Niger Delta Development Commission has inaugurated a committee to review staff welfare and conditions of service.\n\nThe committee is expected to engage relevant stakeholders and examine issues affecting employees. Improved working conditions can contribute to stronger institutional performance and more effective delivery of development programmes.\n\nSource: Premium Times, August 20, 2026.', False),
    ('Education', 'Akwa Ibom University to Receive 1,600-Capacity Hostel', 'A new university hostel in Akwa Ibom will provide 1,600 bed spaces alongside study and common facilities.', 'A new 1,600-capacity hostel facility is set to be inaugurated at a university in Akwa Ibom State. The facility includes 400 en-suite rooms as well as study tables, chairs, reading rooms and a common room.\n\nAdditional accommodation can help universities respond to student housing needs and improve the campus experience.\n\nSource: Premium Times, August 20, 2026.', True),
    ('Education', 'Bayelsa Education Fund Partners British Council to Train 400 Teachers', 'A new programme is targeting 400 teachers in Bayelsa with training in English proficiency and digital teaching methods.', 'An education partnership in Bayelsa State is supporting the training of 400 teachers through a programme organised with the British Council.\n\nThe five-day training focuses on English language proficiency and digital teaching methods. Strengthening teachers’ skills is important for improving classroom delivery and helping schools make better use of digital learning tools.\n\nSource: Premium Times, August 17, 2026.', False),
    ('Technology', 'World Bank Calls for AI Tools Adapted to Local Languages and Institutions', 'The World Bank says artificial intelligence will have greater impact in developing economies when tools are adapted to local languages and institutions.', 'The World Bank has highlighted the importance of adapting artificial intelligence tools to local languages and institutions.\n\nFor Nigeria, where many languages are spoken and digital adoption is expanding, localisation can make AI systems more useful to a wider range of people. Local context also matters when AI is applied to education, agriculture, healthcare, government services and business.\n\nSource: Premium Times, August 20, 2026.', True),
    ('Technology', 'Online Safety and Platform Accountability Take Centre Stage in Nigeria', 'Journalists, regulators, civil society groups and academics have called for stronger accountability from online platforms.', 'A multi-stakeholder dialogue in Nigeria has examined online safety and the responsibilities of digital platforms. Participants included journalists, regulators, civil society representatives and academics.\n\nAs more Nigerians depend on social platforms for communication, business, news and community engagement, responsible technology governance is becoming increasingly important.\n\nSource: Premium Times, August 20, 2026.', False),
    ('Events', 'Nigeria Prepares for Eid ul Mawlid Public Holiday', 'The Federal Government has declared a public holiday to mark Eid ul Mawlid.', 'The Federal Government has declared a public holiday to mark the observance of Eid ul Mawlid.\n\nPublic holidays around major religious and cultural occasions often bring communities together for worship, family gatherings and reflection. Residents are encouraged to make appropriate travel and business arrangements around the holiday.\n\nSource: Premium Times, August 21, 2026.', True),
    ('Events', 'Nigeria’s Tourism and Creative Sector Looks Toward a Longer Festive Season', 'A planned September-to-December tourism season is expected to connect culture, tourism, entertainment and hospitality.', 'Nigeria’s tourism sector is preparing for a coordinated September-to-December season designed to connect culture, tourism, entertainment and hospitality.\n\nThe initiative is expected to create opportunities for event organisers, hotels, restaurants, artists and tourism operators while showcasing Nigerian culture.\n\nSource: Premium Times, August 2026.', False),
    ('Announcements', 'Federal Government Announces Public Holiday for Eid ul Mawlid', 'Nigerians have been notified of a public holiday to commemorate Eid ul Mawlid.', 'The Federal Government has announced a public holiday for the observance of Eid ul Mawlid.\n\nThe announcement is relevant to schools, businesses, government offices and individuals planning activities around the holiday. Citizens are encouraged to confirm operating schedules with organisations and service providers where necessary.\n\nSource: Premium Times, August 21, 2026.', False),
    ('Announcements', 'Presidential Panel Reviews Submissions on State Police Proposal', 'A presidential panel is reviewing submissions from nationwide consultations as work continues on a proposed state police framework.', 'A presidential panel reviewing the proposal for state police is analysing submissions received during nationwide consultations.\n\nThe feedback is being considered alongside the drafting of a proposed bill. Any future framework will need to address accountability, funding, coordination and protection of citizens’ rights.\n\nSource: Premium Times, August 20, 2026.', True),
    ('Lifestyle', 'Enugu Officials Warn Against Adulterated Ingredients in Okpa Preparation', 'Health and food experts in Enugu have warned residents against using adulterated oil and colouring agents when preparing okpa.', 'Officials and a dietician in Enugu State have warned residents about the use of adulterated oil and colouring agents in preparing okpa.\n\nFood safety remains an important part of everyday community health. Consumers are encouraged to buy ingredients from trusted sources and avoid substances whose safety or composition is uncertain.\n\nSource: Premium Times, August 20, 2026.', False),
    ('Lifestyle', 'Climate Change Is Increasing Pressure on Women Farmers With Disabilities', 'A Nigerian study has examined how climate change is affecting women farmers with disabilities.', 'A study by the Advocacy for Women with Disabilities Initiative has examined the effects of climate change on women farmers with disabilities.\n\nThe findings point to the importance of inclusive climate adaptation programmes that consider the needs of women, people with disabilities and other vulnerable groups.\n\nSource: Premium Times, August 21, 2026.', False),
    ('Opinion', 'Nigeria’s Economic Reforms: Stabilisation and the Cost of Adjustment', 'Nigeria’s economic reforms have improved some public-finance indicators while leaving households facing significant short-term pressure.', 'Nigeria’s economic reform programme has produced a complicated picture. The removal of the petrol subsidy and changes to the naira exchange-rate system have been credited by government officials with helping improve public finances, strengthen foreign reserves and attract investment.\n\nAt the same time, households have faced higher living costs and reduced purchasing power. The central question is therefore not only whether macroeconomic indicators improve, but how quickly benefits translate into better living conditions for ordinary Nigerians.\n\nThis is an editorial-style analysis based on recent reporting.\n\nSource: Reuters, August 19, 2026.', True),
    ('Opinion', 'What Better Digital Governance Could Mean for Nigerian Communities', 'As digital platforms become central to communication and business, Nigeria needs policies that support innovation while protecting users.', 'Nigeria’s growing digital economy presents both opportunities and responsibilities. Online platforms now influence how Nigerians communicate, learn, conduct business and receive news.\n\nA strong digital environment should encourage innovation while giving users meaningful protection against abuse and other online harms.\n\nThis is an editorial-style analysis inspired by recent discussions on online safety and technology governance.\n\nSource: Premium Times, August 20, 2026.', False),
    ('Development', 'Federal Executive Council Approves N438 Billion for Road Projects', 'The Federal Executive Council has approved major road projects and concessions as part of ongoing infrastructure development.', 'The Federal Executive Council has approved N438 billion worth of road projects and concessions. The approvals also include arrangements involving trailer parks and highways through public-private partnerships.\n\nRoad infrastructure is important because it connects communities, markets, farms, ports and industrial centres. Effective delivery and maintenance will be essential if these investments are to reduce travel difficulties and support economic activity.\n\nSource: Premium Times, August 20, 2026.', True),
    ('Development', 'Government Approves N540 Billion Upgrade for National Hospital and Cancer Centre', 'The Federal Executive Council has approved funding for upgrades to the National Hospital and development of a cancer centre.', 'The Federal Executive Council has approved N540 billion for upgrading the National Hospital and developing a cancer centre. The government also approved N64.92 billion for modular clinics and a theatre complex.\n\nInvestments in specialist healthcare infrastructure can improve access to treatment and reduce the need for patients to travel for specialised care.\n\nSource: Premium Times, August 20, 2026.', True),
]


class Command(BaseCommand):
    help = 'Populate the Community Newsletter CMS with Nigerian news content.'

    def handle(self, *args, **options):
        categories = {}
        for name, icon in CATEGORIES.items():
            category, _ = Category.objects.update_or_create(name=name, defaults={'icon': icon})
            categories[name] = category

        author = User.objects.filter(is_superuser=True).first() or User.objects.order_by('id').first()
        if not author:
            self.stdout.write(self.style.ERROR("No users found. Run: python manage.py createsuperuser"))
            return

        created = updated = 0
        for category_name, title, excerpt, content, featured in POSTS:
            _, was_created = Post.objects.update_or_create(
                title=title,
                defaults={
                    'excerpt': excerpt,
                    'content': content,
                    'author': author,
                    'category': categories[category_name],
                    'status': 'published',
                    'is_featured': featured,
                },
            )
            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(self.style.SUCCESS(f'News seeding complete: {created} created, {updated} updated.'))
        self.stdout.write(self.style.SUCCESS(f'{len(CATEGORIES)} categories and {len(POSTS)} posts processed.'))