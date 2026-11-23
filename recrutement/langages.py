"""
Catalogue des tags « langages & technologies » proposés sur la fiche For Hire.

Le membre ne tape pas ses tags : il coche dans cette liste, volontairement la
plus large possible (langages, frameworks, bases de données, DevOps, IA, jeu)
pour que chaque profil puisse se décrire précisément. Les libellés sont des
noms propres : ils s'écrivent pareil en français et en anglais, donc pas de
traduction — seuls les TITRES des groupes sont i18n (recrutement.grp_*).

Toute valeur qui n'est pas dans CATALOGUE est refusée à l'enregistrement
(_controler dans views.py) : la base ne contient jamais de texte libre.
"""
# (clé du titre traduit, libellés des tags)
GROUPES = (
    ("langages", [
        "Python", "JavaScript", "TypeScript", "PHP", "Java", "C", "C++", "C#", "Go", "Rust",
        "Kotlin", "Swift", "Ruby", "Dart", "Scala", "Haskell", "Lua", "Perl", "R", "Julia",
        "Elixir", "Erlang", "F#", "Objective-C", "Solidity", "VBA", "COBOL", "Assembly",
        "PowerShell", "Bash", "Groovy", "Zig", "OCaml", "Clojure", "Fortran", "Delphi",
    ]),
    ("web", [
        "HTML", "CSS", "Sass/SCSS", "Tailwind CSS", "Bootstrap", "jQuery", "htmx", "Alpine.js",
        "React", "Vue.js", "Angular", "Svelte", "Next.js", "Nuxt", "Remix", "Astro", "Three.js",
    ]),
    ("back", [
        "Node.js", "Deno", "Bun", "Express.js", "NestJS", "Fastify", "Django", "Flask", "FastAPI",
        "Laravel", "Symfony", "Rails", "Spring Boot", "ASP.NET", ".NET", "Quarkus", "Gin",
        "Phoenix", "GraphQL", "REST", "gRPC", "SOAP",
    ]),
    ("mobile", [
        "Flutter", "React Native", "Android", "iOS", "Ionic", "Xamarin", "Jetpack Compose",
        "SwiftUI", "Kotlin Multiplatform",
    ]),
    ("data", [
        "MySQL", "MariaDB", "PostgreSQL", "SQLite", "MongoDB", "Redis", "Elasticsearch",
        "Firebase", "Supabase", "Cassandra", "DynamoDB", "Oracle", "SQL Server", "ClickHouse",
        "Neo4j",
    ]),
    ("devops", [
        "Git", "GitHub", "GitLab", "Docker", "Kubernetes", "Terraform", "Ansible", "Jenkins",
        "GitHub Actions", "CI/CD", "Linux", "Nginx", "Apache", "AWS", "Azure", "Google Cloud",
        "Vercel", "RabbitMQ", "Kafka", "Prometheus", "Grafana",
    ]),
    ("ia", [
        "TensorFlow", "PyTorch", "scikit-learn", "Pandas", "NumPy", "Matplotlib", "OpenCV",
        "Hugging Face", "LangChain", "OpenAI API", "Jupyter", "Unity", "Unreal Engine", "Godot",
        "Blender",
    ]),
)

# Tous les libellés, dans l'ordre du catalogue (ordre d'affichage des tags enregistrés).
CATALOGUE: tuple[str, ...] = tuple(l for _, items in GROUPES for l in items)

# Pour les tests et le contrôle de saisie (O(1)).
CATALOGUE_ENSEMBLE = frozenset(CATALOGUE)
