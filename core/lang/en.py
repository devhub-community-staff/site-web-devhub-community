"""
Chaînes du site en anglais. Mêmes clés que fr.py (voir les commentaires là-bas).
"""
STRINGS = {

    # --- Métadonnées par défaut ---------------------------------------------
    'site.title_default'      : 'DevHub Community | Developer Hub',
    'site.title_suffix'       : ' | DevHub Community',
    'site.description_default': 'More than a server: an ecosystem for demanding developers. Project sharing, code reviews and technical challenges.',

    # --- En-tête / navigation ------------------------------------------------
    'nav.home'     : 'Home',
    'nav.articles' : 'Articles',
    'nav.showcase' : 'Forum',
    'nav.community': 'Community',
    'nav.contact'  : 'Contact',
    'nav.stats'    : 'Panel admin',

    'header.theme_toggle_aria' : 'Toggle light / dark theme',
    'header.theme_toggle_title': 'Toggle theme',
    'header.theme_label'       : 'Theme',
    'header.join_aria'         : 'Join the DevHub Discord',
    'header.join'              : 'Join',
    'header.join_discord'      : 'Join Discord',
    'header.menu_open'         : 'Open menu',
    'header.menu_close'        : 'Close menu',
    'header.menu_aria'         : 'Navigation menu',
    'header.lang_switch_label' : 'FR',
    'header.lang_switch_title' : 'Lire cette page en français',

    # Sur une page EN, le bandeau s'adresse à un francophone.
    'banner.text' : 'Cette page existe aussi en français.',
    'banner.link' : 'Passer en français',
    'banner.close': 'Fermer',

    # --- Données structurées (JSON-LD) ---------------------------------------
    'ld.org_description': 'DevHub is a French-speaking developer community built around a Discord server and a website. Free programming classes every Saturday at 9 pm (Paris time), technical help, code reviews and a project showcase.',
    'ld.knows_about'    : ['Web Development', 'Computer Programming', 'Python', 'JavaScript', 'PHP', 'Node.js', 'Developer Mutual Aid', 'Code Review', 'Discord Community'],
    'ld.breadcrumb_home': 'Home',
    'ld.faq': [
        ['What is the DevHub community?',
         'DevHub is a French-speaking developer community (~280 members) focused on technical mutual aid, learning to program (notably Python and the Web), sharing projects, and voice classes every Saturday.'],
        ['When do the free programming classes take place?',
         'Programming classes and workshops take place every Saturday evening at 9 pm (Paris time) in voice chat on the DevHub Discord server. They are completely free and open to all levels.'],
        ['How do I join the DevHub Discord server?',
         'Just click the \'Join Discord\' button on the site or use the direct invite link: https:  # discord.gg/dZsnP4XQd8.'],
    ],
    'ld.event_name': 'DevHub Live Programming Class & Workshop',
    'ld.event_desc': 'Weekly live session in Discord voice chat to learn to code: Python, JavaScript, databases and code review.',

    # --- Pied de page --------------------------------------------------------
    'footer.tagline': 'Made with passion by the staff.',
    'footer.about'  : 'About / Python',
    'footer.contact': 'Contact',
    'footer.legal'  : 'Legal & privacy',
    'footer.merged' : 'PlayCode Studio and CodeHelp have merged into DevHub | Partner:',
    'footer.copy_aria': 'Copy the e-mail address',
    'footer.copied' : 'E-mail address copied!',

    # --- Accueil -------------------------------------------------------------
    'home.title'         : 'DevHub - Developer Community & Discord Help Server',
    'home.description'   : 'DevHub, a French-speaking Discord community for developers: free programming classes every Saturday at 9 pm, project showcase and code reviews.',
    'home.hero_h1'       : 'Code better, together',
    'home.hero_subtitle' : 'Join a community of developers: share your projects, grow together, and if you\'re hiring, meet motivated people working on real projects.',
    'home.explore'       : 'Explore the forum',
    'home.join_discord'  : 'Join the Discord',
    'home.widget_title'  : 'DevHub Community Discord widget',
    'home.infos_title'   : 'News',
    'home.importance'    : 'Importance {n}/5',
    'home.infos_error'   : 'Error loading news: ',
    'home.infos_empty'   : 'Nothing to show for now.',
    'home.showcase_title': 'Forum',
    'home.projects_error': 'Error loading projects: ',
    'home.projects_empty': 'No post to show for now.',

    # --- Liste des articles --------------------------------------------------
    'articles.title'      : 'Articles & Technical Guides - DevHub',
    'articles.description': 'Tutorials, technical guides and project write-ups shared by the DevHub developer community.',
    'articles.h1'         : 'Articles & Guides',
    'articles.read'       : 'Read the article',
    'articles.empty'      : 'No article has been published yet.',
    'articles.preview_default': 'Click to read the full article.',
    'articles.date_format': 'M j, Y',
    'articles.read_time'  : '{n} min read',
    'articles.updated'    : 'updated {date}',
    'articles.back'       : 'All articles',
    'articles.copied'     : 'Copied',
    'articles.discuss'    : 'Talk about it on Discord',
    'articles.preview_banner': 'Preview: this page is not published as is.',

    # --- Contact -------------------------------------------------------------
    'contact.title'      : 'Contact & Requests (Classes, Freelance, Partnership) - DevHub',
    'contact.description': 'DevHub contact form: pitch a project, ask for free programming classes or reach our developer network.',
    'contact.h1'         : 'Contact Us',
    'contact.intro'      : 'A question? A project? Send us a message.',
    'contact.success'    : 'Your message was sent successfully! We will get back to you via Discord or email.',
    'contact.error'      : 'Something went wrong while sending. Please fill in every field and try again.',
    'contact.form_aria'  : 'DevHub contact form',
    'contact.email'      : 'Your email',
    'contact.email_placeholder': 'example@mail.com',
    'contact.type'       : 'Request type',
    'contact.type_choose': '-- Choose an option --',
    'contact.type_course'  : 'Class request',
    'contact.type_freelance': 'Freelance service request',
    'contact.type_partner' : 'Partnership request',
    'contact.type_other'   : 'Other',
    'contact.message'    : 'Your message',
    'contact.characters' : 'characters',
    'contact.message_too_long': 'Your message exceeds the 1,000-character limit. Please shorten it and try again.',
    'contact.message_placeholder': 'How can we help you?',
    'contact.honeypot'   : 'Do not fill in this field',
    'contact.send'       : 'Send message',
    'contact.mcp_description': 'Send a message through the DevHub Community contact form (class request, freelance service, partnership or other).',

    # --- À propos / communauté Python ----------------------------------------
    'about.title'      : 'DevHub Community - French-Speaking Python Discord Community & Mutual Aid',
    'about.description': 'DevHub Community, a small French-speaking Discord community (~280 members) about Python, web, bots and projects. Free classes every Saturday at 9 pm.',
    'about.ld_name'    : 'About & Python Discord Community - DevHub Community',
    'about.ld_desc'    : 'DevHub is a small French-speaking Discord community (~280 members) focused on Python, web development, mutual aid and project sharing.',
    'about.ld_event_name': 'DevHub Python Programming Classes & Mutual Aid',
    'about.ld_event_desc': 'Free voice classes every Saturday at 9 pm (Paris time) on the DevHub Community Discord (Python, algorithms, web, code reviews).',
    'about.badge'      : '🇫🇷 French-speaking Discord community (~280 members)',
    'about.h1'         : 'DevHub Community: the Discord community for Python, mutual aid & projects',
    'about.subtitle'   : 'DevHub is a human-sized community of French-speaking developers. Whether you are a Python beginner, a computer-science student or an experienced dev, join us to code together, ask your questions without judgement and move your projects forward. English speakers are welcome too.',
    'about.join'       : 'Join the DevHub Discord',
    'about.courses'    : '🎓 Learn more about the Saturday classes',
    'about.why'        : 'Why join DevHub?',
    'about.cards': [
        ['🐍', 'Python specialty',
         'Python is at the heart of the community: Discord bots (discord.py), task automation, web APIs with FastAPI / Flask, CLI scripts and algorithms.'],
        ['🎓', 'Free classes every Saturday at 9 pm',
         'Every Saturday evening at 9 pm (Paris time) in Discord voice chat, enjoy interactive classes and live-coding sessions (from absolute beginner to advanced algorithms).'],
        ['💬', 'Mutual aid & per-language rooms',
         'Ask questions about your homework, get unstuck on your bugs and chat in our dedicated rooms: Python, JavaScript, PHP, SQL, C/Java and networking.'],
        ['🚀', 'Showcase & code reviews',
         'Show off your open-source or personal projects. Get kind, constructive feedback from other developers to improve your code.'],
        ['🏆', 'Contests & tech challenges',
         'Take part in the Syntax Rush contest or the programming arenas (Battle Arena). Custom goodies reward the most active members.'],
        ['🤝', 'Network & collaborations',
         'Find a partner for your project, offer your freelance services or collaborate with French-speaking students and developers.'],
    ],
    'about.kind_title': 'A friendly community with no marketing fluff',
    'about.kind_text' : 'DevHub Community currently gathers about <strong>280 passionate members</strong>. No hidden paid offers, no aggressive advertising: 100% of the community is dedicated to code, knowledge sharing and collective progress.',
    'about.join_280'  : 'Join the 280+ members on Discord',

    # --- Pages d'erreur ------------------------------------------------------
    'error.404': ['Page not found', 'This page does not exist.', 'The link may be broken, or the page has moved. Check the URL or go back to the home page.'],
    'error.403': ['Access denied', 'You do not have access.', 'This resource is restricted. If you think this is a mistake, contact us.'],
    'error.500': ['Server error', 'Something broke.', 'An internal server error occurred. Please try again in a few moments.'],

    # --- Error page: actions ----------------------------------------------
    'error.back'       : 'Previous page',
    'error.code_label' : 'Error {code}',

    # --- Discord login (member gate, shared with the stats) ----------------
    'gate.badge_members'  : 'Members only',
    'gate.badge_staff'    : 'Staff only',
    'gate.login'          : 'Sign in with Discord',
    'gate.note_privacy'   : 'We only read your username, your roles and whether you are on the DevHub server. No password, no messages read, nothing else.',
    'gate.note_persist'   : 'Just once: you stay signed in for 30 days, even after closing the browser.',
    'gate.not_member'     : 'Not a member yet?',
    'gate.join'           : 'Join the Discord',
    'gate.err_echange'    : 'The Discord sign-in did not go through. Try again in a moment.',
    'gate.err_utilisateur': 'Could not fetch your Discord account. Try again.',
    'gate.err_non-membre' : 'This account is not a member of the DevHub server. Join us, then come back to this page.',
    'gate.err_refus'      : 'Authorization refused on Discord. Without it we cannot check that you are a member.',
    'gate.staff_only_lead': 'You are signed in as {name}, but this page is restricted to the DevHub staff (🪶 Trainee Moderator and above).',
    'gate.staff_only_note': 'Wrong account? Sign out and sign back in with your staff account. Just got promoted? It is picked up within 24 hours, or right away after signing out and back in.',


    # --- Locked member info (visitors without a linked account) -------------
    'lock.lead' : 'Member XP, levels and statistics are reserved for linked accounts.',
    'lock.cta'  : 'Link your account',
    'lock.aria' : 'Hidden member information',

    # --- User menu (header) -------------------------------------------------
    'user.menu_aria'   : 'Your account menu',
    'user.logged_as'   : 'Signed in as',
    'user.staff'       : 'Staff',
    'user.stats'       : '📊 Statistics',
    'user.ranking'     : '🏆 Activity ranking',
    'user.logout'      : 'Sign out',

    # --- Stats (staff dashboard) -------------------------------------------
    'stats.title'       : 'Statistics',
    'stats.login_lead'  : 'The dashboard is restricted to the DevHub staff. Sign in with Discord: we check your role on the server, nothing else.',

    # --- Legal notice / privacy (mentions-legales.php) ----------------------
    'legal.title'       : 'Legal notice & privacy',
    'legal.description' : 'Legal notice, personal data (GDPR), cookies, usage rules and vulnerability disclosure for the DevHub Community website.',
    'legal.h1'          : 'Legal notice & privacy',
    'legal.lead'        : 'Who runs this site, what it records about you, why, and how to exercise your rights. Written to be read, not to scare you.',
    'legal.updated'     : 'Last updated: {date}',
    'legal.updated_date' : 'September 21, 2026',
    'legal.toc_aria'    : 'Contents',
    'legal.sections': [
        ['editeur', 'Site publisher', '''
            <p><strong>DevHub Community</strong> is a personal, volunteer-run, non-profit website that supports the Discord community of the same name.</p>
            <p><strong>Publishing manager:</strong> Luc Griffon (“Lux Gryphon”), creator and developer of the site.<br>
            <strong>Contact:</strong> through the <a href="/en/contact.php">contact form</a> or on the <a href="https://discord.gg/dZsnP4XQd8" target="_blank" rel="noopener noreferrer">Discord server</a>.</p>
            <p>The site shows no advertising and sells nothing.</p>
        '''],
        ['hebergeur', 'Hosting', '''
            <p>The site runs on a virtual private server (VPS) rented from:</p>
            <p><strong>Hostinger International Ltd.</strong><br>61 Lordou Vironos Street, 6023 Larnaca, Cyprus<br>
            Server located in Frankfurt (Germany, European Union) — <a href="https://www.hostinger.com" target="_blank" rel="noopener noreferrer">hostinger.com</a></p>
        '''],
        ['donnees', 'Personal data (GDPR)', '''
            <p>The data controller is the site publisher (see above). Here is, plainly, everything the site and the DevHub Discord bot record.</p>
            <div class="legal-table-wrap"><table>
                <tr><th>What</th><th>Why</th><th>How long</th></tr>
                <tr><td><strong>Contact form</strong>: email, request type, message</td><td>To reply to you. The message is forwarded to a private staff channel on Discord; it is not stored in the site database.</td><td>As long as needed to handle the request.</td></tr>
                <tr><td><strong>Discord sign-in</strong> (member- and staff-only pages): Discord ID, username, avatar, roles on the server</td><td>To check you are a member of the server (and staff for the statistics). We read neither your private messages, nor your email, nor your other servers.</td><td>Session + 30-day cookie, cleared on sign-out. Membership is re-checked once a day.</td></tr>
                <tr><td><strong>Visit statistics</strong>: page viewed, <em>hashed</em> IP address (irreversible, salted), referrer, device type, browser</td><td>To know which pages are read. No direct identifier, no profiling.</td><td>Kept in aggregate form.</td></tr>
                <tr><td><strong>Activity on the Discord server</strong> (collected by the DevHub bot, for server members): username, avatar, status, message count, channels, excerpts of public messages, voice time, daily presence, activity points</td><td>To run the community: activity ranking, contests, staff dashboard (moderation, animation).</td><td>While you are a member of the server. Deleted on request.</td></tr>
                <tr><td><strong>AI-generated profile summary</strong> (from your public messages on the server, via the Mistral AI API)</td><td>To give the staff an overview of a member\'s interests (help, pointing to the right channels). Visible to staff only.</td><td>Regenerated periodically; deleted with the profile.</td></tr>
            </table></div>
            <p><strong>Who can access it?</strong> The site owner and the DevHub staff (moderators and above), only for the purposes above. No data is sold or shared with advertisers.</p>
            <p><strong>Third-party services</strong> used by your browser or by the site:</p>
            <ul>
                <li><strong>Discord</strong> (discord.com) — OAuth sign-in and the “members online” widget on the home page (sandboxed iframe). <a href="https://discord.com/privacy" target="_blank" rel="noopener noreferrer">Discord policy</a>.</li>
                <li><strong>Google Fonts</strong> (fonts.googleapis.com) — Inter typeface. Google receives your IP address when the font loads. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Google policy</a>.</li>
                <li><strong>cdnjs / Cloudflare</strong> — Font Awesome icons. <a href="https://www.cloudflare.com/privacypolicy/" target="_blank" rel="noopener noreferrer">Cloudflare policy</a>.</li>
                <li><strong>Mistral AI</strong> (api.mistral.ai, France) — profile summaries, sorting of announcements and English translation of server content. <a href="https://mistral.ai/terms#privacy-policy" target="_blank" rel="noopener noreferrer">Mistral policy</a>.</li>
            </ul>
        '''],
        ['cookies', 'Cookies & local storage', '''
            <p>The site uses <strong>no advertising or analytics cookies</strong>. The only cookies are technical ones (exempt from consent), hence no banner:</p>
            <div class="legal-table-wrap"><table>
                <tr><th>Name</th><th>Purpose</th><th>Lifetime</th></tr>
                <tr><td><code>devhub_session</code></td><td>Session after a Discord sign-in (“stay signed in”: signed token, not readable by JavaScript).</td><td>30 days, sliding.</td></tr>
                <tr><td><code>csrftoken</code></td><td>Protects forms against forged submissions from another site (anti-CSRF).</td><td>1 year.</td></tr>
                <tr><td><code>devhub_lang</code></td><td>Remember that you picked your language (so we stop offering the other one).</td><td>180 days.</td></tr>
                <tr><td><code>devhub_theme</code> (local storage)</td><td>Remember light / dark mode.</td><td>Until you clear it.</td></tr>
            </table></div>
            <p>The Discord widget on the home page loads in an isolated iframe (<code>sandbox</code>): it cannot read the site\'s cookies.</p>
        '''],
        ['droits', 'Your rights', '''
            <p>Under the GDPR you can request <strong>access</strong> to, <strong>correction</strong> or <strong>deletion</strong> of your data, or <strong>object</strong> to its processing — for instance ask the bot to stop recording your activity on the server, or ask for your profile and its AI summary to be deleted.</p>
            <p>Just write through the <a href="/en/contact.php">contact form</a> or send a private message to a staff member on Discord, stating your Discord username. Reply within one month at most.</p>
            <p>If you believe your rights are not respected, you can lodge a complaint with the French data protection authority, the <a href="https://www.cnil.fr/en" target="_blank" rel="noopener noreferrer">CNIL</a>.</p>
        '''],
        ['regles', 'Usage rules', '''
            <ul>
                <li>The site and the Discord server are spaces for developers helping each other: respect, kindness, no harassment and no illegal content.</li>
                <li>The contact form is for genuine requests (classes, projects, partnerships). Automated or abusive submissions are blocked and ignored.</li>
                <li>Restricted pages (ranking, statistics) are reachable only through your Discord account; do not share your access.</li>
                <li>The full server rules are posted on the Discord server itself and prevail for everything that happens there.</li>
            </ul>
        '''],
        ['propriete', 'Content & intellectual property', '''
            <p>Articles and the site code are written by the publisher and the community. You may quote and share them with attribution (a link to the page). Projects shown in the showcase remain the property of their authors.</p>
            <p>Brands and logos mentioned (Discord, Python, etc.) belong to their respective owners.</p>
            <p>AI crawlers and search engines may read the public content of the site: see <a href="/llms.txt">/llms.txt</a> and <a href="/ai.txt">/ai.txt</a>.</p>
        '''],
        ['securite', 'Report a security vulnerability', '''
            <p>Found a vulnerability in the site, the bot or the infrastructure? Please report it <strong>privately</strong> (contact form or private message to the staff on Discord) rather than publicly, and allow a reasonable time to fix it. No exploitation beyond the proof, no access to other members\' data.</p>
            <p>This policy is also published in <a href="/.well-known/security.txt">/.well-known/security.txt</a>. Serious reports are credited in <a href="/humans.txt">/humans.txt</a> if you wish.</p>
        '''],
    ],

    # --- Contenus traduits par l'IA (annonces, projets) ----------------------
    'i18n.machine_notice': 'Translated from French',

    # --- Navigation: new pages (server anniversary, 11 Oct 2026) --------------
    'nav.dashboard': 'Dashboard',
    'nav.shop'     : 'Shop',
    'nav.moi'      : 'My space',
    'nav.roadmap'  : 'Roadmap',
    'nav.recrutement': 'Hiring',

    # --- Public dashboard ------------------------------------------------------
    'dash.title'       : 'DevHub Dashboard - The community in numbers',
    'dash.description' : 'Members, activity over the last 14 days, most active members, levels: the DevHub Discord server in numbers, updated every 5 minutes.',
    'dash.h1'          : 'The community in numbers',
    'dash.lead'        : 'Everything happening on the DevHub Discord, measured by the bot: messages, mutual help, shared projects, voice. XP is your points over the last {n} days — nothing is kept for life.',
    'dash.cta_moi'     : 'See my space',
    'dash.bientot'     : 'Collecting data…',
    'dash.kpi_membres'     : 'Members',
    'dash.kpi_membres_sub' : '{n} accounts including bots',
    'dash.kpi_enligne'     : 'Online',
    'dash.kpi_enligne_sub' : 'Today\'s peak: {n}',
    'dash.kpi_actifs'      : 'Active over {n} d',
    'dash.kpi_actifs_sub'  : '{p} points earned',
    'dash.kpi_messages'    : 'Messages over {n} d',
    'dash.kpi_messages_sub': '{h} h of voice with others',
    'dash.courbe_titre'    : 'Activity over the last 30 days',
    'dash.courbe_total'    : '{p} points in total',
    'dash.courbe_pic'      : 'Peak: {p} pts / day',
    'dash.top_actifs'      : 'Most active ({n} d)',
    'dash.top_xp'          : 'Since the beginning',
    'dash.niveau_n'        : 'Level {n} · {nom}',
    'dash.jours_actifs'    : '{n} active days',
    'dash.niveaux_titre'   : 'Members per level',
    'dash.bareme_titre'    : 'How points are earned',
    'dash.bareme_msg'      : 'Messages',
    'dash.bareme_msg_txt'  : '1 pt per useful message (15 characters minimum, no spam), +1 if it is really developed. Cap: 40 pts / day.',
    'dash.bareme_aide'     : 'Helping',
    'dash.bareme_aide_txt' : '2 pts for replying to someone. Help and project channels count ×1.5.',
    'dash.bareme_projet'   : 'Projects',
    'dash.bareme_projet_txt': '8 pts for opening a project post or a discussion. 1 pt per reaction received.',
    'dash.bareme_vocal'    : 'Voice',
    'dash.bareme_vocal_txt': '1 pt per 5-minute slot in voice with at least one other person (2 h max / day).',
    'dash.bareme_regul'    : 'Consistency',
    'dash.bareme_regul_txt': '+3 pts every day you are active. A little every day beats one big day.',
    'dash.bareme_xp'       : 'XP is 14 days',
    'dash.bareme_xp_txt'   : 'Your XP is your points over the last {n} days: it sets your level and unlocks the shop. Nothing is kept for life — what matters is being here now.',
    'dash.maj'             : 'Numbers recomputed every 5 minutes by the bot. Last update: {d} (UTC).',
    'dash.menu_aria'       : 'Quick access to dashboard sections',
    'dash.menu_chiffres'   : 'Key numbers',
    'dash.menu_activite'   : 'Activity',
    'dash.menu_top_actifs' : 'Most active',
    'dash.menu_top_xp'     : 'Top XP',
    'dash.menu_niveaux'    : 'Levels',
    'dash.menu_bareme'     : 'Scoring',

    # --- Dashboard preview on the home page -----------------------------------
    'home.dash_title'    : 'The community in numbers',
    'home.dash_more'     : 'See the full dashboard',
    'home.dash_moi_title': 'My space',
    'home.dash_moi_more' : 'See my space',
    'home.dash_moi_login': 'Sign in with Discord to see your XP, level and activity.',
    'home.dash_niveaux'  : 'The levels',
    'home.dash_top'      : 'Most active ({n} d)',
    'home.infos_more'    : 'All announcements',
    'home.showcase_more' : 'The whole forum',
    'home.voir_tout'      : 'See all',
    'home.infos_latest'  : 'Latest announcements',
    'home.showcase_latest': 'Latest posts',

    # --- My space --------------------------------------------------------------
    'moi.title'       : 'My DevHub space',
    'moi.description' : 'Your XP, level, activity on the DevHub Discord and the history of your points.',
    'moi.gate_titre'  : 'My space',
    'moi.gate_texte'  : 'Your XP, level and activity on the server. Sign in with Discord: we only check that you are a member.',
    'moi.logout'      : 'Sign out',
    'moi.aucun_point' : 'No points yet: your XP will show up here a few minutes after your first useful message on the Discord.',
    'moi.niveau_ligne': 'Level {n} · {nom}',
    'moi.rang_activite': '#{r} of {n} in activity ({j} d)',
    'moi.kpi_xp'      : 'XP ({j} d)',
    'moi.kpi_xp_sub'  : '#{r} of {n} members',
    'moi.kpi_xp_sub0' : 'No points yet',
    'moi.kpi_cumul'   : 'Since the beginning',
    'moi.kpi_cumul_sub': '#{r} of {n} overall',
    'moi.kpi_activite': 'Activity {j} d',
    'moi.kpi_activite_sub': '{n} active days out of the last {j}',
    'moi.kpi_jours'   : 'Active days',
    'moi.kpi_jours_sub': 'Since {d}',
    'moi.kpi_messages': 'Counted messages',
    'moi.kpi_messages_sub': '{r} replies · {t} posts opened',
    'moi.niveau_suivant': '{xp} XP to go for level {n} · {nom}',
    'moi.niveau_max'  : 'Maximum level reached!',
    'moi.jours_titre' : 'Your last {j} days',
    'moi.jours_sub'   : 'points per day',
    'moi.aujourdhui'  : 'Today',
    'moi.cats_titre'  : 'Where your points come from',
    'moi.cats_note'   : 'Over the last {j} days, raw points before caps.',
    'moi.cat_messages': 'Messages',
    'moi.cat_entraide': 'Helping',
    'moi.cat_projets' : 'Projects',
    'moi.cat_reactions': 'Reactions',
    'moi.cat_vocal'   : 'Voice',
    'moi.cat_questions': 'Questions',
    'moi.cat_bonus'   : 'Bonus',
    'moi.histo_titre' : 'Latest points',
    'moi.histo_sub'   : 'last 25 events',
    'moi.histo_vide'  : 'Nothing yet.',
    'moi.ev_message'  : 'Message',
    'moi.ev_reponse'  : 'Reply to someone',
    'moi.ev_thread'   : 'Post opened',
    'moi.ev_reaction_recue' : 'Reaction received',
    'moi.ev_reaction_donnee': 'Reaction given',
    'moi.ev_vocal'    : 'Voice (5 min)',
    'moi.ev_question' : 'Question of the day',
    'moi.ev_bonus'    : 'Bonus',
    'moi.ev_achat'    : 'Shop',
    'moi.note'        : 'Points recomputed every 5 minutes. XP only keeps the last 14 days. Days are counted in UTC.',

    # --- List pages: announcements and showcase --------------------------------
    'annonces.title'      : 'DevHub community announcements',
    'annonces.description': 'All announcements from the DevHub Discord server: events, contests, lessons, news. Automatically summarised and ranked by importance.',
    'annonces.h1'         : 'Announcements',
    'annonces.lead'       : 'Everything announced on the Discord, newest first.',
    'showcase.title'      : 'DevHub community forum',
    'showcase.description': 'Questions, shared projects and dev requests posted in the DevHub Discord forums (Python, JavaScript, web…), summarised for the site.',
    'showcase.h1'         : 'Forum',
    'showcase.lead'       : 'Posts from the Discord forums, summarised and sorted automatically, newest first. The discussion goes on on Discord.',
    'forum.tous'          : 'All',
    'forum.filtre'        : 'Filter by forum',
    'forum.tags'          : 'Keywords',
    'forum.voir_discord'  : 'View on Discord',
    'forum.f_question'    : 'Questions',
    'forum.f_python'      : 'Python',
    'forum.f_javascript'  : 'JavaScript',
    'forum.f_web'         : 'Web',
    'forum.f_autres'      : 'Other languages',
    'forum.f_projets'     : 'Shared projects',
    'forum.f_demandes'    : 'Dev requests',
    'pagination.prev'     : 'Newer',
    'pagination.next'     : 'Older',
    'pagination.page'     : 'Page {p} / {n}',

    # --- Shop ---------------------------------------------------------------------
    'shop.title'       : 'DevHub Shop - Services reserved for active members',
    'shop.description' : 'The DevHub community shop: services unlocked by your activity level on the Discord, nothing to pay. Hosting, tools and perks for active members.',
    'shop.h1'          : 'Shop',
    'shop.lead'        : 'Nothing to pay here: you unlock. Each service requires a level, and your level is your activity over the last 14 days on the Discord. To keep a service, you must still have that level at the end of each month.',
    'shop.tag_bientot'   : 'Coming soon',
    'shop.tag_abonnement': 'Subscription',
    'shop.tag_unique'    : 'One-off',
    'shop.cond_niveau'   : 'Level {n} required',
    'shop.cond_quota'    : 'To keep at the end of each month (one month of credit)',
    'shop.voir_roadmap'  : 'See the roadmap',
    'shop.se_connecter'  : 'Sign in to unlock',
    'shop.sabonner'      : 'Subscribe',
    'shop.debloquer'     : 'Unlock',
    'shop.vide'          : 'Nothing on the shelves yet.',
    'shop.moi_niveau'    : 'Level {n} · {nom}',
    'shop.moi_xp'        : '{xp} XP over 14 days',
    'shop.mes_commandes' : 'My services',
    'shop.aucune_commande': 'You have not unlocked anything yet.',
    'shop.cmd_depuis'    : 'Since {d}',
    'shop.cmd_quota'     : 'Level {n} required: {xp} / {q} XP · month ends in {j} day(s)',
    'shop.cmd_retard'    : 'late: {xp} XP to regain before the 15th',
    'shop.cmd_suspendue' : 'Suspended: level not regained. Cancel, then request it again once you are active again.',
    'shop.resilier'      : 'Cancel',
    'shop.confirm_resilier': 'Cancel this service? The staff will be notified and the service shut down.',
    'shop.statut_active'   : 'Active',
    'shop.statut_retard'   : 'Late',
    'shop.statut_suspendue': 'Suspended',
    'shop.statut_terminee' : 'Done',
    'shop.statut_annulee'  : 'Cancelled',
    'shop.ok_commande'   : 'Noted! Your service is active: you can use it right now.',
    'shop.ok_resiliation': 'Service cancelled. The staff has been notified.',
    'shop.err_connexion' : 'Sign in with Discord to unlock a service.',
    'shop.err_csrf'      : 'The page expired, reload it and try again.',
    'shop.err_indisponible': 'This service is not available.',
    'shop.err_niveau'    : 'Level {n} required',
    'shop.err_deja'      : 'Already unlocked',
    'shop.err_stock'     : 'No slot left',
    'shop.err_technique' : 'Technical error, please try again in a moment.',
    'shop.regles_titre'  : 'How it works',
    'shop.regle_1'       : '<b>Nothing to pay.</b> A service simply requires a level. Your level comes from your XP, i.e. your points over the last 14 days.',
    'shop.regle_2'       : '<b>Stay active.</b> To keep a subscription you must still have the level at the end of each month. Three days before, the bot DMs you if you are short.',
    'shop.regle_3'       : '<b>One month of credit.</b> Lost the level at month end? You have until the 15th of the next month to regain it. Otherwise the service is suspended.',

    # --- Roadmap ------------------------------------------------------------------
    'roadmap.title'      : 'DevHub Roadmap - What is coming',
    'roadmap.description': 'What the DevHub community is preparing: XP and levels, dashboards, shop, question of the day, hosting sandbox. Follow the progress.',
    'roadmap.h1'         : 'Roadmap',
    'roadmap.lead'       : 'What we are preparing for the website, the bot and the Discord. Dates are indicative.',
    'roadmap.statut_en_cours': 'In progress',
    'roadmap.statut_prevu'   : 'Planned',
    'roadmap.statut_idee'    : 'Idea',
    'roadmap.statut_fait'    : 'Done',
    'roadmap.shop_bientot'   : 'Coming soon in the shop',
    'roadmap.vide'           : 'Nothing announced yet.',

    # --- Recruitment (page /recrutement/ in English) ---------------------------
    'recrutement.title'      : 'Hiring - Available developers from the DevHub community',
    'recrutement.description': 'Find your next developer: available DevHub server members, their activity and direct contact on the community Discord.',
    'recrutement.badge'      : '🔎 Hiring',
    'recrutement.h1'         : 'Find your next developer',
    'recrutement.lead'       : 'DevHub server members ready to join a project, a startup or a team are gathered here, with a profile refreshed live from Discord. Like a profile? "I\'m interested" opens the server invitation — you lead the conversation.',
    'recrutement.cta_voir'   : 'See the profiles',
    'recrutement.cta_discord': 'Join the Discord',
    'recrutement.profiles_title': 'Available profiles',
    'recrutement.how_title'  : 'How does it work?',
    'recrutement.how': [
        ['🔍', 'Pick a profile',
         'Level, activity and join date: each card shows what matters to know whether the member fits your project.'],
        ['💬', 'Click "I\'m interested"',
         'The Discord server invitation opens: join it and talk to the member directly. No form, no middleman.'],
        ['🤝', 'Work out the details together',
         'You discuss the scope, budget and timeline on the server or in DMs. Recruiting them as a staff member comes next (arriving soon).'],
    ],
    'recrutement.contact_title': 'Not finding the right fit?',
    'recrutement.contact_text': 'Tell us what you need: we will put you in touch with a community member who matches your project.',
    'recrutement.contact_cta': 'Write to us',
    # "I'm interested" button
    'recrutement.interesse_btn': "I'm interested",
    'recrutement.interesse_aria': 'Join Discord to hire {name}',
    'recrutement.new_note': 'Discord server invitation',
    # Real profiles: server members wearing the recruitment role
    'recrutement.reels_sub'   : '{n} member(s) holding the "{role}" role — profile fetched live from Discord.',
    'recrutement.reel_niveau' : 'Level {n}',
    'recrutement.meta_messages': 'messages',
    'recrutement.meta_vocal'  : 'in voice',
    'recrutement.meta_xp14'   : 'XP (14d)',
    'recrutement.meta_depuis' : 'Member since',
    'recrutement.reels_vide'  : 'No member holds this role on the server yet — check back later!',
    # "For Hire" profile: edited by the role holder, visible to everyone
    'recrutement.meta_experience': 'years of experience',
    'recrutement.edit_btn'    : 'Edit my profile',
    'recrutement.edit_aria'   : 'Edit my For Hire profile',
    'recrutement.moi_notice'  : 'Is this your profile? Add your display name, description, languages and experience: the update is visible to every visitor.',
    'recrutement.profil_ok'   : 'Profile saved: everyone now sees the update on this page.',
    'recrutement.edit_gate_titre': 'Link your Discord account',
    'recrutement.edit_gate_texte': 'The For Hire profile is edited with the Discord account holding the role on the server.',
    'recrutement.form_title'  : 'Edit my For Hire profile',
    'recrutement.form_lead'   : 'These details replace your name on the recruitment page only: your Discord account and @handle stay the same.',
    'recrutement.form_compte' : 'Linked Discord account: {name}',
    'recrutement.form_aria'   : 'Form to edit my For Hire profile',
    'recrutement.field_pseudo': 'Display name',
    'recrutement.pseudo_help' : 'The nickname shown on the site cards, in place of your Discord name — {pseudo} characters max.',
    'recrutement.pseudo_placeholder': 'e.g. Nina Dev',
    # Card profile picture (initial / Discord / uploaded photo)
    'recrutement.field_avatar': 'Profile picture',
    'recrutement.avatar_help': 'The picture shown on your card. By default: a pattern generated from your display name.',
    'recrutement.avatar_initiale': 'Default',
    'recrutement.avatar_initiale_aide': 'A unique pattern generated from your display name.',
    'recrutement.avatar_discord': 'Discord',
    'recrutement.avatar_discord_aide': 'Your current Discord avatar.',
    'recrutement.avatar_photo': 'My photo',
    'recrutement.avatar_photo_aide': 'A photo of your own, picked from your device.',
    'recrutement.avatar_photo_choisir': 'File to upload',
    'recrutement.avatar_photo_aide2': 'JPG, PNG or WebP — {mo} MB max. The photo is scaled down to {taille} px so it stays sharp and lightweight.',
    'recrutement.avatar_couleur': 'Another colour',
    'recrutement.field_github': 'GitHub account',
    'recrutement.github_help' : 'Your handle or profile URL — {max} characters max. Leave empty to show nothing.',
    'recrutement.github_placeholder': 'e.g. ninadev or github.com/ninadev',
    'recrutement.github_aria' : 'GitHub profile of {name}',
    'recrutement.field_description': 'Description',
    'recrutement.description_help': 'What you offer, your availability, your projects… — {desc} characters max.',
    'recrutement.description_placeholder': 'e.g. Python developer, available for 2 to 6 month contracts, I also rescue legacy projects.',
    'recrutement.field_langages': 'Languages & technologies',
    'recrutement.langages_help': 'Pick up to {n} tags: they are what makes your profile show up.',
    'recrutement.field_experience': 'Years of experience',
    'recrutement.experience_help': 'A whole number between 0 and {exp}. Leave empty to show nothing.',
    'recrutement.experience_placeholder': 'e.g. 3',
    'recrutement.save'        : 'Save profile',
    'recrutement.cancel'      : 'Back to profiles',
    # Tag groups offered (recrutement/langages.py)
    'recrutement.grp_langages': 'Languages',
    'recrutement.grp_web'     : 'Web & front-end',
    'recrutement.grp_back'    : 'Back-end & frameworks',
    'recrutement.grp_mobile'  : 'Mobile',
    'recrutement.grp_data'    : 'Databases',
    'recrutement.grp_devops'  : 'DevOps, cloud & tools',
    'recrutement.grp_ia'      : 'AI, data & game',
    # Edit refused / form errors
    'recrutement.err_interdit': 'Only a member holding the For Hire role on the DevHub server can edit this profile.',
    'recrutement.err_pseudo'  : 'Display name too long: {pseudo} characters maximum.',
    'recrutement.err_github'  : 'Invalid GitHub handle: letters, digits and hyphens only, no leading or trailing hyphen ({github} characters max).',
    'recrutement.err_description': 'Description too long: {desc} characters maximum.',
    'recrutement.err_langage' : 'One of the tags is not part of the offered list.',
    'recrutement.err_langages_trop': 'Too many tags: {n} at most.',
    'recrutement.err_experience': 'Invalid experience: a whole number between 0 and {exp} years.',
    'recrutement.err_avatar_mode': 'Pick one of the three profile pictures offered.',
    'recrutement.err_avatar_manquant': 'Pick an image to upload first (or another picture source).',
    'recrutement.err_avatar_type': 'Unreadable image: only a JPG, PNG or WebP file is accepted.',
    'recrutement.err_avatar_taille': 'Photo too heavy: {mo} MB maximum.',
    'recrutement.err_avatar_dimensions': 'Photo too large in resolution ({mp} megapixels max): scale it down before uploading.',
    'recrutement.err_base'    : 'Could not save the profile right now — please try again later.',
    # Simulation page (local)
    'recrutement.ticket_simulation_title': 'Recruitment ticket simulated ✅',
    'recrutement.simulation_notice': '⚠️ You are in a local environment. In production, a Discord ticket would be created automatically.',
    'recrutement.ticket_details': 'Ticket details',
    'recrutement.developpeur': 'Developer',
    'recrutement.recruteur': 'Recruiter',
    'recrutement.role': 'Role',
    'recrutement.message': 'Message',
    'recrutement.what_happens_in_prod': 'What happens in production?',
    'recrutement.prod_explanation': 'In production, the following actions are performed:',
    'recrutement.prod_step1': 'A Discord message is sent to DevHub staff',
    'recrutement.prod_step2': "The message contains your information and the developer's details",
    'recrutement.prod_step3': 'Staff will put you in touch with the concerned developer',
    'recrutement.back_to_profiles': 'Back to profiles',
    'recrutement.ticket_success': 'Your recruitment request has been sent successfully!',
    'recrutement.ticket_error': 'An error occurred while sending your request.',
    'recrutement.error_profil_not_found': 'Profile not found.',
    'recrutement.default_message': 'I am interested in your profile for a project',
    'recrutement.default_message_dev': "'I am interested in {dev_pseudo} (@{dev_handle})'s profile, {dev_role}, for a project. Can you put us in touch?'",
    'recrutement.simulation_mode': 'Simulation mode activated: you are in a local environment. The ticket will be simulated.',
    'recrutement.ticket_being_created': 'Your recruitment ticket is being created...',
    'recrutement.simulation_form_notice': 'You are in simulation mode (local). In production, this form will send a Discord notification to staff to create a recruitment ticket.',
    # --- Bot hosting (/en/hebergement/) --------------------------------------
    'heb.title'        : 'Discord bot hosting - DevHub',
    'heb.description'  : 'Host your Discord bot (Node.js or Python) on the DevHub community infrastructure: an isolated space and a panel to start it and read its logs. Unlocked by your activity level.',
    'heb.h1'           : 'Discord bot hosting',
    'heb.lead'         : 'Your Discord bot runs 24/7 on the community infrastructure, in an isolated space, and you manage it from a panel. Like the rest of the shop, it is unlocked by your activity level: nothing to pay.',
    'heb.tag_ouvert'   : 'Open',
    'heb.q_bots'       : 'bot(s)',
    'heb.q_ram'        : 'RAM per bot',
    'heb.q_cpu'        : 'CPU per bot',
    'heb.q_disque'     : 'disk per bot',
    'heb.q_mo'         : 'MB',
    'heb.cta_shop'     : 'Request it in the shop',
    'heb.ouvrir_panel' : 'Open the panel',
    'heb.aucun_plan'   : 'Plans will be shown here when hosting opens.',
    'heb.etapes_titre' : 'How it works',
    'heb.etape_1'      : '<b>Reach the level</b> the plan asks for. Your level is your recent activity on the Discord; you can see it on your personal page.',
    'heb.etape_2'      : '<b>Request the plan in the shop</b>, giving your bot\'s name and language (Node.js or Python).',
    'heb.etape_3'      : '<b>Your access is active right away.</b> As soon as the order is saved, the panel recognises your Discord account.',
    'heb.etape_4'      : '<b>Sign in to the panel with Discord.</b> The panel checks with the site that your access is active: no new password.',
    'heb.etape_5'      : '<b>Deploy your bot</b> from a public Git repository or a ZIP archive, add your token as an environment variable, start it, read its logs.',
    'heb.regles_titre' : 'Rules and limits',
    'heb.regle_1'      : '<b>Discord bots and algo-battle bots only</b>, in Node.js or Python. No website, no game server, no open port to the outside.',
    'heb.algo_titre'   : 'A bot for algo-battle',
    'heb.algo_texte'   : 'The <b>algo-battle bot hosting</b> plan keeps your bot in the arena 24/7: it earns XP on level 1 (level 2 will open at 500 XP) and slowly raises your loot chance bonus while your PC sleeps. Smaller than Discord bot hosting, it unlocks earlier.',
    'heb.algo_lien'    : 'The step-by-step guide (in French)',
    'heb.regle_2'      : '<b>An isolated space.</b> Your bot runs in its own container: it sees neither the other bots nor the rest of the infrastructure.',
    'heb.regle_3'      : '<b>Limited resources</b> per bot (RAM, CPU, disk, processes), according to your plan. A bot that goes over is restarted or stopped.',
    'heb.regle_4'      : '<b>Forbidden:</b> mining, network scanning, spam, attacks, illegal content, bypassing the limits. Abuse ends your access without notice.',
    'heb.regle_5'      : '<b>Keep your level.</b> Like any shop subscription: win the level back before the 15th of the next month, otherwise the service is suspended, then stopped.',
    'heb.regle_6'      : '<b>Your secrets stay yours.</b> Your bot token is stored encrypted and never shown in clear. Back up your code: the staff does not guarantee your data is kept.',
    'heb.faq_titre'    : 'Frequently asked questions',
    'heb.faq'          : [
        ['Can I host an algo-battle bot?',
         'Yes, with the dedicated plan: your bot connects to the algo-battle API with your account (Discord ID + the password you chose with /algo-battle connexion), stored as a secret environment variable. Everything is explained in the guide « Héberger son bot algo-battle » (in French).'],
        ['Do I have to pay?',
         'No. Like the rest of the shop, hosting is unlocked by an activity level on the Discord and kept by staying active.'],
        ['Which languages are supported?',
         'Node.js and Python. DevHub provides the runtime: you provide your code and a start command, no Dockerfile.'],
        ['Can my bot have a website or an API?',
         'Not for now: hosting is limited to bots that connect to Discord. No inbound port is opened.'],
        ['What happens if I lose my level?',
         'You get a month of credit: until the 15th of the next month to win it back. After that the service is suspended and your bot is stopped; you can request it again once you are active again.'],
        ['Who can see my code?',
         'The DevHub staff can see your bot\'s state and logs to help or moderate. Your token is never shown.'],
        ['How do I cancel?',
         'From the Shop page, the "Cancel" button on your service: the bot is stopped, then your data is deleted after a retention period.'],
    ],
    'heb.en_savoir_plus': 'How it works, rules and limits',
    'shop.bientot_dispo' : 'Coming soon',
    'shop.ouvrir_panel' : 'Open the panel',
}
