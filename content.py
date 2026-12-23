"""Everything PulseBot knows about Hack The Cure 2026. Update this file when plans change
(times, prizes, office hours), then redeploy."""
from datetime import datetime, timezone

# ---------------------------------------------------------------- server ids
GUILD_ID = 1579154304219095222

CH_ANNOUNCEMENTS = 1581128327576555672
CH_SCHEDULE = 1581342475128406156
CH_FAQ = 1581342476923568180
CH_JUDGING = 1581342479834157267
CH_RESOURCES = 1581342481595768975
CH_QUESTIONS = 1581135107815637002
CH_TEAM_FORMATION = 1581342531034284093   # forum
CH_REQUEST_MENTOR = 1581342532493774879   # forum
CH_MENTORS_STAFF = 1581342519571259552    # private: mentors + staff
CH_GAMES = 1581342513359364309
CH_BOT_COMMANDS = 1581342514538090606
FUN_CHANNELS = {CH_GAMES, CH_BOT_COMMANDS}

ROLE_HACKER = 1581342437559898253
ROLE_MENTOR = 1581128899453259958
ROLE_MODERATOR = 1579208634725048600
ROLE_ADMIN = 1581128857703022734
ROLE_FOUNDER = 1581473698123223091
ROLE_JUDGE = 1581128962158104626
STAFF_ROLES = {ROLE_MENTOR, ROLE_MODERATOR, ROLE_ADMIN, ROLE_FOUNDER}

# Forum tags
TEAM_TAGS = {
    'looking_for_team': 1581472097853509671,
    'looking_for_members': 1581472097883131954,
    'team_full': 1581472097883131955,
}

# ---------------------------------------------------------------- tracks
TRACKS = {
    'disease': {
        'name': 'Disease Detection & Prevention', 'emoji': '🦠',
        'brief': 'Catch an outbreak sooner. Screen more people for less money. Make infection control work in a place with no lab nearby.',
        'channel': 1581342493893591175, 'voice': 1581342501799854121,
        'team_tag': 1581472097883131956, 'mentor_tag': 1581472099002875921,
    },
    'education': {
        'name': 'Health Education & Misinformation', 'emoji': '📣',
        'brief': 'Good health advice is hard to find and harder to trust. Make it easier to read, easier to check, and available in more languages.',
        'channel': 1581342495416258762, 'voice': 1581342502793908254,
        'team_tag': 1581472097883131957, 'mentor_tag': 1581472099002875922,
    },
    'access': {
        'name': 'Healthcare Access & Equity', 'emoji': '🏥',
        'brief': 'Distance, cost and a missing bus route keep people away from care. Close that gap for someone the system tends to skip.',
        'channel': 1581342497613946900, 'voice': 1581342505780125768,
        'team_tag': 1581472097883131958, 'mentor_tag': 1581472099002875923,
    },
    'maternal': {
        'name': 'Maternal, Child & Reproductive Health', 'emoji': '🤱',
        'brief': 'Pregnancy, birth and the first years of life are where small gaps do the most damage. Pick one and close it.',
        'channel': 1581342498675101696, 'voice': 1581342506786758657,
        'team_tag': 1581472097883131959, 'mentor_tag': 1581472099015598080,
    },
    'nutrition': {
        'name': 'Nutrition & Food Security', 'emoji': '🥗',
        'brief': 'Hunger is rarely only a shortage of food. Work on the price, the distance, or the specific nutrients a community is missing.',
        'channel': 1581342499782270976, 'voice': 1581342508154355894,
        'team_tag': 1581472097883131960, 'mentor_tag': 1581472099015598081,
    },
    'environment': {
        'name': 'Environmental Development', 'emoji': '🌍',
        'brief': 'Air, heat and pollution damage health long before anyone sees a doctor. Push for cleaner energy, cut exposure to toxic chemicals and waste, or make those risks easier to see and avoid.',
        'channel': 1581342500927316049, 'voice': 1581342511459467336,
        'team_tag': 1581472097883131961, 'mentor_tag': 1581472099015598082,
    },
}
MENTOR_RESOLVED_TAG = 1581472099015598083

# ---------------------------------------------------------------- key times (UTC)
# EST is UTC-5 for the whole event.
def utc(y, mo, d, h=0, mi=0):
    return datetime(y, mo, d, h, mi, tzinfo=timezone.utc)

DAY1 = utc(2026, 12, 27, 5, 0)          # Sun Dec 27, 00:00 EST
DEADLINE = utc(2027, 1, 3, 4, 59)       # Sat Jan 2, 11:59 pm EST
JUDGING_DAY = utc(2027, 1, 3, 13, 0)    # Sun Jan 3, 8:00 am EST (exact slots TBC)
# Set these once the times are confirmed (UTC). None = "time to be announced".
OPENING_CEREMONY = None
CLOSING_CEREMONY = None

# Deadline reminders posted in #announcements: (key, time before deadline in hours, ping hackers?)
REMINDERS = [('24h', 24, True), ('6h', 6, False), ('1h', 1, True), ('closed', 0, False)]


def ts(dt, style='F'):
    """Discord timestamp: shows in each reader's own time zone."""
    return f'<t:{int(dt.timestamp())}:{style}>'


SITE = 'https://hackthecure.world'
EMAIL = 'hackthecureoutreach@gmail.com'
DEVPOST = 'https://hackthecure.devpost.com/'
DEVPOST_DEADLINE = utc(2026, 12, 21, 4, 59)   # Sun Dec 20, 11:59 pm EST
LINKS = {
    'Devpost (required)': DEVPOST,
    'Website': SITE,
    'Email': EMAIL,
    'Instagram': 'https://www.instagram.com/hackthecure',
    'LinkedIn': 'https://www.linkedin.com/company/hack-the-cure-hackathon/',
}

RUBRIC = [
    ('30%', 'Health impact', 'Who is better off if this works, and by how much? How would you actually reach them?'),
    ('25%', 'Evidence and feasibility', 'Is the problem documented, and could your team realistically keep building this after the competition?'),
    ('20%', 'Originality', 'It does not have to be the first of its kind, but show how you stand out in a way that creates impact.'),
    ('15%', 'Execution', 'How much of it works? A rough prototype that works beats a polished idea description.'),
    ('10%', 'Communication', 'Your 3:30 pitch: could a judge from another track, or a student new to your idea, understand why it matters?'),
]

FAQ = {
    'devpost': ('Do I need to join Devpost?', f'Yes, it is required. Every competitor must join {DEVPOST} by Sun Dec 20 at 11:59 pm EST ({ts(DEVPOST_DEADLINE)} your time) or their registration is forfeited. Projects are submitted there. One random competitor who joins wins a free .xyz domain.'),
    'who': ('Who can take part?', 'Any student aged 13 to 18, anywhere in the world. No CS class or hackathon experience needed.'),
    'code': ('Do I need to know how to code?', 'Nope. Come with an idea, a plan and a team, and learn along the way. Mentors are there to help.'),
    'cost': ('How much does it cost?', 'Nothing. No entry fee, no travel, no software to buy.'),
    'team': ('How big can a team be?', f'1 to 4 people, and solo is fine. Use `/lfg` or browse <#{CH_TEAM_FORMATION}> to find people.'),
    'timezone': ('What time zone is the event in?', 'Everything is scheduled in EST, but PulseBot shows times in your own time zone. Ceremonies are recorded.'),
    'online': ('How much do I need to be online?', 'Three fixed points: the opening ceremony, your live pitch on the morning of Sun Jan 3 (EST), and the closing ceremony that evening. Ceremonies are recorded; the rest is your own build time.'),
    'build': ('What can I build?', 'An app, website, hardware prototype, research tool, campaign or policy proposal: anything that answers your track brief.'),
    'rules': ('Can I bring an existing project?', 'No. Projects must be started on or after Dec 27. Open-source libraries are fine. Codebases are checked before the awards.'),
    'submit': ('What do I submit, and when?', f'On Devpost: your project plus a pitch video of up to 3 minutes 30 seconds, by Sat Jan 2 at 11:59 pm EST ({ts(DEADLINE)} your time). The video is your backup if your connection drops during the live pitch.'),
    'pitch': ('How does judging work?', 'On Sun Jan 3 (morning EST) every team pitches live to two judges over Zoom for 3:30, hard cap. Scored out of 100 on the rubric (`/rubric`). Pitch slots are spread out so every time zone gets a reasonable time.'),
    'prizes': ('What are the prizes?', f'Each track has its own prizes, so you are only judged against your own track. Details will be posted in <#{CH_JUDGING}>.'),
    'help': ('I am stuck. Who helps?', f'Use `/mentor` (or post in <#{CH_REQUEST_MENTOR}>), or drop into your track\'s office-hours voice room. `/officehours` shows when each mentor is on.'),
    'roles': ('How do I pick or change my track?', 'Click the server name at the top left, then **Channels & Roles**, and choose your tracks.'),
    'contact': ('How do I contact the organisers?', f'Ask in <#{CH_QUESTIONS}> or email {EMAIL}.'),
}

# ---------------------------------------------------------------- knowledge for the AI
def knowledge_text():
    tracks = '\n'.join(f'- {t["name"]}: {t["brief"]} (chat <#{t["channel"]}>)' for t in TRACKS.values())
    rubric = '\n'.join(f'- {w} {n}: {d}' for w, n, d in RUBRIC)
    faq = '\n'.join(f'- Q: {q} A: {a}' for q, a in FAQ.values())
    return f"""HACK THE CURE 2026 — FACTS (the only source of truth)
- Free, week-long online hackathon for students aged 13 to 18, anywhere in the world, to fix something in global health. Run as a non-profit by volunteers. Website {SITE}. Email {EMAIL}.
- REQUIRED: every competitor must join the Devpost ({DEVPOST}) by Sun Dec 20, 2026 at 11:59 pm EST, or their registration is forfeited. They must also be in this Discord. All projects are submitted on Devpost. One randomly chosen competitor who joins wins a free .xyz domain.
- Dates: Sun Dec 27, 2026 to Sun Jan 3, 2027. All official times are EST (UTC-5).
- Day 1, Sun Dec 27: opening ceremony and track kickoff; the judging rubric is handed out; team forming runs all day. Exact ceremony time: not announced yet.
- Days 2 to 7, Mon Dec 28 to Sat Jan 2: build time. Each track's three mentors hold drop-in office hours in the track's office-hours voice room (times below; /officehours shows them in your time zone and who is on now). Nothing to book.
- Submissions close Sat Jan 2 at 11:59 pm EST on Devpost: the project plus a pitch video of up to 3 minutes 30 seconds. The video is the backup if a team's connection drops during the live pitch.
- Sun Jan 3, morning EST: live judging. Every team pitches live to two judges over Zoom, 3 minutes 30 seconds, hard cap. Pitch slots are spread out so every time zone gets a reasonable time. Exact slots: not announced yet.
- Sun Jan 3, evening EST: closing ceremony. Winners announced; every team gets written scores afterwards. Ceremonies are recorded. Exact time: not announced yet.
- Teams of 1 to 4. Solo is fine. Projects must be started on or after Dec 27; open-source libraries are fine; existing projects are not. Codebases are checked before the awards.
- Anything that answers a track brief counts: app, website, hardware prototype, research tool, campaign or policy proposal. No coding experience needed.
- Each track has its own prizes, its own three mentors, its own chat and office-hours voice room. Prize details: not announced yet.
- Mentor sign-ups are full. People interested in judging can email {EMAIL}.
- There are 13 judges from companies including NVIDIA, Microsoft, Meta, Tesla, Twitch, Datadog, Fluidstack and Augment.

TRACKS
{tracks}

MENTORS AND OFFICE HOURS (EST; TBD = not announced yet)
{office_hours_knowledge()}

JUDGING RUBRIC (out of 100, two judges per project)
{rubric}

FAQ
{faq}

DISCORD SERVER GUIDE
- Track roles: pick or change them any time by clicking the server name, then Channels & Roles.
- Rules: be kind; keep it safe for 13+; protect your privacy; right channel, no spam; build it during the week; respect mentors and judges; follow Discord's rules.
- #announcements for news, #schedule for the week, #faq, #judging-and-prizes, #resources, #questions for asking organisers.
- #team-formation (forum) to find teammates; PulseBot's /lfg makes a post there.
- #request-a-mentor (forum) when stuck; PulseBot's /mentor makes a post and alerts the mentors.
- Track chats and track office-hours voice rooms; Team Rooms 1 to 4 for voice; Lounge and Co-working voice.
- Games: Wordle and Chess through the App Launcher in #games, #bot-commands, Lounge, Co-working and Team Rooms. PulseBot has /trivia, /prognosis, /kudos and /leaderboard.
- PulseBot commands: /deadline /schedule /rubric /faq /tracks /links /pulse /officehours /lfg /teamfull /mentor /resolved /trivia /leaderboard /kudos /prognosis /break /ask /help.
"""


# ---------------------------------------------------------------- fun
TRIVIA = [
    # (question, [options], correct index, explanation)
    ('Which organ makes insulin?', ['Liver', 'Pancreas', 'Kidney', 'Spleen'], 1, 'Beta cells in the pancreas make insulin, which lowers blood sugar.'),
    ('Who discovered penicillin in 1928?', ['Louis Pasteur', 'Alexander Fleming', 'Edward Jenner', 'Joseph Lister'], 1, 'Fleming noticed mould killing bacteria on a petri dish.'),
    ('Edward Jenner\'s 1796 vaccine protected against which disease?', ['Polio', 'Measles', 'Smallpox', 'Rabies'], 2, 'He used cowpox to protect against smallpox: the first vaccine.'),
    ('Which is the only human disease ever eradicated worldwide?', ['Polio', 'Smallpox', 'Measles', 'Malaria'], 1, 'Smallpox was declared eradicated in 1980.'),
    ('Malaria is spread by which insect?', ['Aedes mosquito', 'Anopheles mosquito', 'Tsetse fly', 'Sandfly'], 1, 'Female Anopheles mosquitoes carry the Plasmodium parasite.'),
    ('Dengue fever is mainly spread by which insect?', ['Aedes mosquito', 'Anopheles mosquito', 'Housefly', 'Tick'], 0, 'Aedes mosquitoes spread dengue, Zika and chikungunya.'),
    ('Your skin makes which vitamin in sunlight?', ['Vitamin A', 'Vitamin C', 'Vitamin D', 'Vitamin K'], 2, 'UVB light lets skin make vitamin D.'),
    ('A lack of which vitamin causes scurvy?', ['Vitamin B12', 'Vitamin C', 'Vitamin D', 'Vitamin E'], 1, 'Sailors on long voyages got scurvy until citrus fruit was added.'),
    ('In treating diarrhoea, what does ORS stand for?', ['Oral rehydration solution', 'Organic recovery serum', 'Oxygen restoration system', 'Oral response sugar'], 0, 'Clean water, salt and sugar: one of the cheapest life-savers in medicine.'),
    ('What does WHO stand for?', ['World Hospital Organisation', 'World Health Organization', 'Worldwide Health Office', 'World Healing Order'], 1, 'The UN agency for global public health, founded in 1948.'),
    ('About how many bones are in the adult human body?', ['106', '206', '306', '406'], 1, 'Babies are born with around 270; some fuse as they grow.'),
    ('Which blood type is the universal red-cell donor?', ['AB positive', 'A negative', 'O negative', 'B positive'], 2, 'O negative red cells lack A, B and RhD antigens.'),
    ('Which protein in red blood cells carries oxygen?', ['Keratin', 'Collagen', 'Haemoglobin', 'Insulin'], 2, 'Haemoglobin contains iron, which binds oxygen.'),
    ('What does DNA stand for?', ['Deoxyribonucleic acid', 'Dinitrogen acid', 'Dual nucleic array', 'Deoxyribose nitrate'], 0, 'DNA carries the genetic instructions for living things.'),
    ('Tuberculosis mostly attacks which organ?', ['Heart', 'Lungs', 'Liver', 'Brain'], 1, 'TB usually infects the lungs, though it can spread elsewhere.'),
    ('Florence Nightingale is known as the founder of modern what?', ['Surgery', 'Nursing', 'Vaccination', 'Pharmacy'], 1, 'She also used statistics and charts to push for cleaner hospitals.'),
    ('Worldwide, the most common cause of anaemia is a lack of which mineral?', ['Calcium', 'Zinc', 'Iron', 'Sodium'], 2, 'Iron deficiency is the leading cause of anaemia globally.'),
    ('Too little iodine in the diet can cause which swelling of the thyroid?', ['Goitre', 'Gout', 'Glaucoma', 'Gingivitis'], 0, 'Iodised salt has cut goitre rates dramatically.'),
    ('PM2.5 air pollution means particles smaller than how many micrometres?', ['0.25', '2.5', '25', '250'], 1, 'They are small enough to reach deep into the lungs and bloodstream.'),
    ('What does BMI stand for?', ['Body mass index', 'Blood mineral intake', 'Basic metabolic indicator', 'Bone mass index'], 0, 'Weight in kg divided by height in metres squared.'),
    ('What is a typical resting heart rate for adults?', ['30 to 50 bpm', '60 to 100 bpm', '110 to 140 bpm', '150 to 180 bpm'], 1, 'Very fit athletes can be lower.'),
    ('What is normal human body temperature, roughly?', ['35°C', '37°C', '39°C', '41°C'], 1, 'About 37°C (98.6°F), varying a little through the day.'),
    ('Which organs filter blood to make urine?', ['Lungs', 'Kidneys', 'Gallbladder', 'Stomach'], 1, 'Your kidneys filter about 180 litres of blood plasma a day.'),
    ('Antibiotics work against which of these?', ['Viruses', 'Bacteria', 'Allergies', 'All of these'], 1, 'They do nothing against viruses like colds and flu.'),
    ('Which virus causes COVID-19?', ['H1N1', 'SARS-CoV-2', 'HIV', 'Ebola virus'], 1, 'SARS-CoV-2 is a coronavirus first identified in 2019.'),
    ('Cholera mainly spreads through what?', ['Mosquito bites', 'Contaminated water or food', 'Coughing', 'Touching skin'], 1, 'Clean water and sanitation are the main defence.'),
    ('In epidemiology, what does R0 describe?', ['How deadly a disease is', 'How many people one case infects on average', 'How long symptoms last', 'How fast a vaccine works'], 1, 'If R0 is above 1, an outbreak can grow.'),
    ('What are the tiny air sacs in your lungs called?', ['Alveoli', 'Villi', 'Nephrons', 'Bronchi'], 0, 'Oxygen and carbon dioxide swap places across their thin walls.'),
    ('What is the largest organ of the human body?', ['Liver', 'Brain', 'Skin', 'Lungs'], 2, 'An adult\'s skin weighs around 3 to 4 kg.'),
    ('Kwashiorkor is a severe form of malnutrition caused by too little what?', ['Protein', 'Vitamin C', 'Water', 'Sugar'], 0, 'It causes swelling, often in young children after weaning.'),
    ('Child stunting is measured as low what for age?', ['Weight', 'Height', 'Head size', 'Arm length'], 1, 'Stunting means low height-for-age, a sign of long-term undernutrition.'),
    ('Which UN agency focuses on children?', ['UNESCO', 'UNICEF', 'UNHCR', 'UNDP'], 1, 'UNICEF works on child health, nutrition, education and protection.'),
    ('WHO recommends exclusive breastfeeding for the first how many months?', ['2', '4', '6', '12'], 2, 'Then continued breastfeeding with other foods up to 2 years or beyond.'),
    ('What does ICU stand for?', ['Internal care unit', 'Intensive care unit', 'Immediate cure unit', 'Infection control unit'], 1, 'For patients who need constant monitoring.'),
    ('Which instrument measures blood pressure?', ['Stethoscope', 'Sphygmomanometer', 'Thermometer', 'Otoscope'], 1, 'The cuff-and-gauge device, said "sfig-mo-ma-nom-eter".'),
    ('Hypertension means what?', ['Low blood sugar', 'High blood pressure', 'Fast breathing', 'High fever'], 1, 'It often has no symptoms, which is why checking matters.'),
    ('Hepatitis is inflammation of which organ?', ['Heart', 'Liver', 'Kidney', 'Pancreas'], 1, '"Hepat-" means liver.'),
    ('Cataract surgery replaces which part of the eye?', ['Retina', 'Cornea', 'Lens', 'Iris'], 2, 'The cloudy natural lens is swapped for a clear artificial one.'),
    ('Who created the Python programming language?', ['Guido van Rossum', 'Linus Torvalds', 'James Gosling', 'Brendan Eich'], 0, 'Python was first released in 1991.'),
    ('What does HTML stand for?', ['HyperText Markup Language', 'High Tech Modern Language', 'Hyperlink Text Machine Logic', 'Home Tool Markup Language'], 0, 'HTML gives a web page its structure.'),
    ('What does API stand for?', ['Application Programming Interface', 'Automated Program Instruction', 'Applied Protocol Integration', 'App Process Index'], 0, 'An API is how programs talk to each other.'),
    ('Which data format looks like {"key": "value"}?', ['CSV', 'JSON', 'XML', 'YAML'], 1, 'JavaScript Object Notation, used by most web APIs.'),
    ('Which git command saves your staged changes?', ['git push', 'git commit', 'git clone', 'git pull'], 1, 'Commit saves locally; push sends it to GitHub.'),
    ('What does HTTP status 404 mean?', ['Server error', 'Not found', 'Unauthorised', 'OK'], 1, 'The page or resource does not exist.'),
    ('In binary, what is 1010?', ['8', '10', '12', '1010'], 1, '8 + 0 + 2 + 0 = 10.'),
    ('In web pages, which language mainly controls colours and layout?', ['HTML', 'CSS', 'SQL', 'Python'], 1, 'CSS: Cascading Style Sheets.'),
]

PROGNOSIS = [
    'Prognosis: excellent. ✅', 'Vitals look strong. Yes.', 'Signs point to yes.', 'Clinical trials say yes.',
    'Pulse is racing… that\'s a yes. 💓', 'Results inconclusive. Run more tests. 🧪', 'Ask again after a water break. 💧',
    'Second opinion recommended. 🩺', 'The data is not significant. Probably not.', 'Strong negative. Do not proceed. 🚫',
    'Doctor\'s orders: absolutely.', 'Symptoms suggest… no.', 'The lab results are still cooking. Try again.',
    'Peer review says yes, with minor revisions.',
]

BREAKS = [
    'Stand up and stretch your arms over your head for 30 seconds. 🙆',
    'Drink a full glass of water. Your brain is about 75% water. 💧',
    'Look at something 20 feet away for 20 seconds (the 20-20-20 rule for your eyes). 👀',
    'Walk around for two minutes. Bugs are easier to spot after a reset. 🚶',
    'Roll your shoulders back ten times and unclench your jaw. 😌',
    f'Play today\'s Wordle in <#{CH_GAMES}> (App Launcher → Wordle). 🟩',
    f'Run `/trivia` in <#{CH_GAMES}> and win a point for your leaderboard spot. 🧠',
    'Take five slow breaths: in for 4, hold for 4, out for 6. 🫁',
    'Grab a snack with some protein. Hackers run on more than caffeine. 🥜',
    'Tell a teammate one thing they did well today. 💬',
]


# ---------------------------------------------------------------- mentors & office hours
# Hours are EST (UTC-5). daily(first_day, last_day, start, end) = same hours every day;
# days([...]) = (month, day, start, end) per window. An end past 24 means after midnight.
# None = hours not submitted yet (shown as TBD).
EST_OFFSET = 5


def daily(first, last, start, end):
    from datetime import date
    out, d = [], date(*first)
    while d <= date(*last):
        out.append((d.year, d.month, d.day, start, end))
        d = d.fromordinal(d.toordinal() + 1)
    return {'daily': True, 'windows': out}


def days(rows):
    return {'daily': False, 'windows': [((2027 if m == 1 else 2026), m, d, s, e) for m, d, s, e in rows]}


EVENT_DAYS = ((2026, 12, 27), (2027, 1, 3))

MENTORS = {
    'disease': [
        ('Destiny Sha', 'McMaster University, Mechatronics Engineering', daily(*EVENT_DAYS, 21, 23)),
        ('Sergio Demara', 'Brown University, MPH', daily(*EVENT_DAYS, 14, 17)),      # 12-3 pm Arizona time
        ('Ismail Azfar', 'University of Manchester, Computer Science', days([
            (12, 26, 19, 21), (12, 27, 18, 21), (12, 28, 18, 21), (12, 29, 18, 21), (12, 30, 18, 21),
            (12, 31, 18, 21), (1, 1, 18, 21), (1, 2, 18, 21), (1, 3, 18, 19)])),
    ],
    'education': [
        ('Subash Rajaseelan', 'SigIQ AI, Chief of Staff', daily(*EVENT_DAYS, 21, 23)),
        ('Malek Hammoud', 'McMaster University, Computer Science', daily(*EVENT_DAYS, 10, 12)),
        ('Pavan Kumar Dubasi', 'VibeTensor, Founder', daily(*EVENT_DAYS, 8.5, 10.5)),   # 7-9 pm India time
    ],
    'access': [
        ('Vedhalakshmi Rajasankar', 'Brown University, PhD', days([
            (12, 27, 8, 10), (12, 28, 10, 12), (12, 29, 13, 15), (12, 30, 13, 15),
            (12, 31, 13, 15), (1, 1, 13, 15), (1, 2, 13, 15), (1, 3, 13, 15)])),
        ('Anisha Mukerjee', 'Brown University, MPH', daily(*EVENT_DAYS, 3, 7)),
        ('Animesh Alang', 'UC Santa Cruz, Computer Engineering', daily((2026, 12, 28), (2027, 1, 1), 16, 18)),
    ],
    'maternal': [
        ('Samiksha Sanjeev', 'Cornell University, Biomedical Engineering', daily(*EVENT_DAYS, 12, 15)),
        ('Tami Akerele', 'Brown University, MPH', daily(*EVENT_DAYS, 10, 12)),       # 9-11 am Central
        ('Abigail Adegbiji', 'University of Saskatchewan, Engineering', daily(*EVENT_DAYS, 15, 18)),
    ],
    'nutrition': [
        ('Stephanie Nkansah', 'McMaster University, Software Engineering', days([
            (12, 27, 5, 6), (12, 27, 8, 9), (12, 27, 12, 14),
            (12, 28, 5, 6), (12, 28, 8, 9), (12, 28, 12, 14),
            (12, 29, 7, 10),
            (12, 30, 5, 6), (12, 30, 8, 9), (12, 30, 13, 14),
            (12, 31, 5, 6), (12, 31, 8, 9), (12, 31, 13, 14),
            (1, 1, 5, 6), (1, 1, 8, 9), (1, 1, 13, 14),
            (1, 2, 5, 6), (1, 2, 8, 9),
            (1, 3, 12, 13)])),
        ('Jacob Moyer', 'North Dakota State University, Computer Science', daily(*EVENT_DAYS, 13, 16)),
        ('Zakariya Zia', 'Western University, Kinesiology & Ivey', days([   # Lima time = EST
            (m, d, s, e) for m, d in ((12, 27), (12, 28), (12, 29), (12, 30), (12, 31), (1, 1), (1, 2), (1, 3))
            for s, e in ((0, 1), (13, 14), (18, 19))])),
    ],
    'environment': [
        ('Abhi Somala', 'Cornell University, Computer Engineering', daily(*EVENT_DAYS, 17, 21)),
        ('Ben Smith', 'Monash University, PhD', daily((2026, 12, 26), (2027, 1, 2), 21, 25)),
        ('Heerkumar Patel', 'University of Saskatchewan, Computer Science', daily(*EVENT_DAYS, 15, 18)),
    ],
}


def window_utc(w):
    from datetime import timedelta
    y, m, d, s, e = w
    base = datetime(y, m, d, tzinfo=timezone.utc) + timedelta(hours=EST_OFFSET)
    return base + timedelta(hours=s), base + timedelta(hours=e)


def hour_text(h):
    h %= 24
    hr, mins = int(h), round((h - int(h)) * 60)
    return f'{12 if hr % 12 == 0 else hr % 12}{f":{mins:02d}" if mins else ""} {"am" if hr < 12 else "pm"}'


def day_text(y, m, d):
    return datetime(y, m, d).strftime('%a %b ') + str(d)


def hours_text(hours):
    """Office hours in EST, plus each reader's own time for daily schedules."""
    if hours is None:
        return 'Office hours **TBD**'
    ws = hours['windows']
    if hours['daily']:
        s, e = window_utc(ws[0])
        first, last = ws[0][:3], ws[-1][:3]
        night = ws[0][4] > 24
        span = f'{day_text(*first)} – {day_text(*last)}'
        return (f'Every {"night" if night else "day"}, {span}\n'
                f'**{hour_text(ws[0][3])} – {hour_text(ws[0][4])} EST** · {ts(s, "t")} – {ts(e, "t")} your time')
    lines, by_day = [], {}
    for w in ws:
        by_day.setdefault(w[:3], []).append(f'{hour_text(w[3])} – {hour_text(w[4])}')
    for day, spans in by_day.items():
        lines.append(f'{day_text(*day)}: {", ".join(spans)}')
    return 'EST, varies by day:\n' + '\n'.join(lines)


def mentors_on_now(at):
    on = []
    for key, people in MENTORS.items():
        for name, _, hours in people:
            if hours and any(s <= at < e for s, e in map(window_utc, hours['windows'])):
                on.append((key, name))
    return on


def office_hours_knowledge():
    out = []
    for key, people in MENTORS.items():
        out.append(f'{TRACKS[key]["name"]} (office hours in its voice room):')
        for name, aff, hours in people:
            out.append(f'  - {name} ({aff}): ' + hours_text(hours).replace('\n', ' ').replace(' your time', ' in the reader\'s time'))
    return '\n'.join(out)
