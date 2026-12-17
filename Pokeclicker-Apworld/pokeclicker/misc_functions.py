def functionify(text):
    text = text.strip().replace("é", "e").replace(" ", "_").replace("-", "_")
    text = text.replace("\\'", "'").replace(".", "_").replace("'", "").replace("(", "").replace(")", "").lower()
    while "__" in text:
        text = text.replace("__", "_")
    return text.rstrip("_")

def get_random_pirate_treasure_map_dungeon(world):
    return world.random.choice([
        'Viridian Forest',
        'Mt. Moon',
        'Diglett\'s Cave',
        'Rock Tunnel',
        'Rocket Game Corner',
        'Pokémon Tower',
        'Silph Co.',
        'Power Plant',
        'Seafoam Islands',
        'Pokémon Mansion',
        'Mt. Ember Summit',
        'Berry Forest',
        'New Island',
        'Victory Road',
        'Cerulean Cave',
        'Sprout Tower',
        'Ruins of Alph',
        'Union Cave',
        'Slowpoke Well',
        'Ilex Forest',
        'Burned Tower',
        'Olivine Lighthouse',
        'Tin Tower',
        'Whirl Islands',
        'Mt. Mortar',
        'Team Rocket\'s Hideout',
        'Radio Tower',
        'Ice Path',
        'Dark Cave',
        'Tohjo Falls',
        'Victory Road Johto',
        'Mt. Silver',
    ])