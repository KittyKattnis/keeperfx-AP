from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region
from . import enums
from .world import get_val

if TYPE_CHECKING:
    from .world import DungeonKeeperWorld

# A region is a container for locations ("checks"), which connects to other regions via "Entrance" objects.
# Many games will model their Regions after physical in-game places, but you can also have more abstract regions.
# For a location to be in logic, its containing region must be reachable.
# The Entrances connecting regions can have rules - more on that in rules.py.
# This makes regions especially useful for traversal logic ("Can the player reach this part of the map?")

# Every location must be inside a region, and you must have at least one region.
# This is why we create regions first, and then later we create the locations (in locations.py).


def create_and_connect_regions(world: DungeonKeeperWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: DungeonKeeperWorld) -> None:
    world.multiworld.regions += [Region(enums.OVERWORLD, world.player, world.multiworld),
                                 Region(enums.IN_GAME, world.player, world.multiworld)]

    for level in enums.KeeperLevelName:
        world.multiworld.regions += [Region(level, world.player, world.multiworld)]

    for room in enums.KeeperRoomName:
        world.multiworld.regions += [Region(f"{enums.BUILD}{room}", world.player, world.multiworld)]

    if world.options.IncludeImpsInPool:
        world.multiworld.regions += [Region(f"{enums.ATTRACT}{enums.KeeperImpName}", world.player, world.multiworld)]

    if world.options.secret_levels:
        for level in enums.KeeperSecretLevelName:
            world.multiworld.regions += [Region(level, world.player, world.multiworld)]


def connect_regions(world: DungeonKeeperWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).
    overworld = world.get_region(enums.OVERWORLD)
    in_game = world.get_region(enums.IN_GAME)
    eversmile = world.get_region(get_val(enums.KeeperLevelName.LEVEL_001))
    cosyton = world.get_region(get_val(enums.KeeperLevelName.LEVEL_002))
    waterdreamwarm = world.get_region(get_val(enums.KeeperLevelName.LEVEL_003))
    flowerhat = world.get_region(get_val(enums.KeeperLevelName.LEVEL_004))
    lushmeadow = world.get_region(get_val(enums.KeeperLevelName.LEVEL_005))
    snuggledell = world.get_region(get_val(enums.KeeperLevelName.LEVEL_006))
    wishvale = world.get_region(get_val(enums.KeeperLevelName.LEVEL_007))
    tickle = world.get_region(get_val(enums.KeeperLevelName.LEVEL_008))
    moonbrushwood = world.get_region(get_val(enums.KeeperLevelName.LEVEL_009))
    nevergrim = world.get_region(get_val(enums.KeeperLevelName.LEVEL_010))
    hearth = world.get_region(get_val(enums.KeeperLevelName.LEVEL_011))
    elfsdance = world.get_region(get_val(enums.KeeperLevelName.LEVEL_012))
    buffyoak = world.get_region(get_val(enums.KeeperLevelName.LEVEL_013))
    sleepiburgh = world.get_region(get_val(enums.KeeperLevelName.LEVEL_014))
    woodlyrhyme = world.get_region(get_val(enums.KeeperLevelName.LEVEL_015))
    tulipscent = world.get_region(get_val(enums.KeeperLevelName.LEVEL_016))
    mirthshire = world.get_region(get_val(enums.KeeperLevelName.LEVEL_017))
    blaiseend = world.get_region(get_val(enums.KeeperLevelName.LEVEL_018))
    mistle = world.get_region(get_val(enums.KeeperLevelName.LEVEL_019))
    skybirdtrill = world.get_region(get_val(enums.KeeperLevelName.LEVEL_020))

    # Okay, now we can get connecting. For this, we need to create Entrances.
    # Entrances are inherently one-way, but crucially, AP assumes you can always return to the origin region.
    # One way to create an Entrance is by calling the Entrance constructor.
    overworld.connect(eversmile, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_001.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_001.value, world.player))
    eversmile.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_001.value})")
    overworld.connect(cosyton, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_002.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_002.value, world.player))
    cosyton.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_002.value})")
    overworld.connect(waterdreamwarm, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_003.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_003.value, world.player))
    waterdreamwarm.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_003.value})")
    overworld.connect(flowerhat, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_004.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_004.value, world.player))
    flowerhat.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_004.value})")
    overworld.connect(lushmeadow, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_005.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_005.value, world.player))
    lushmeadow.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_005.value})")
    overworld.connect(snuggledell, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_006.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_006.value, world.player))
    snuggledell.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_006.value})")
    overworld.connect(wishvale, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_007.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_007.value, world.player))
    wishvale.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_007.value})")
    overworld.connect(tickle, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_008.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_008.value, world.player))
    tickle.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_008.value})")
    overworld.connect(moonbrushwood, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_009.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_009.value, world.player))
    moonbrushwood.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_009.value})")
    overworld.connect(nevergrim, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_010.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_010.value, world.player))
    nevergrim.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_010.value})")
    overworld.connect(hearth, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_011.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_011.value, world.player) & (state.count(enums.KeeperProgressiveName.PROGRESSIVE_LEVEL_CAP.value, world.player) >= 2))
    hearth.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_011.value})")
    overworld.connect(elfsdance, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_012.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_012.value, world.player))
    elfsdance.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_012.value})")
    overworld.connect(buffyoak, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_013.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_013.value, world.player))
    buffyoak.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_013.value})")
    overworld.connect(sleepiburgh, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_014.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_014.value, world.player))
    sleepiburgh.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_014.value})")
    overworld.connect(woodlyrhyme, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_015.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_015.value, world.player))
    woodlyrhyme.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_015.value})")
    overworld.connect(tulipscent, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_016.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_016.value, world.player))
    tulipscent.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_016.value})")
    overworld.connect(mirthshire, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_017.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_017.value, world.player) & (state.count(enums.KeeperProgressiveName.PROGRESSIVE_LEVEL_CAP.value, world.player) >= 3))
    mirthshire.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_017.value})")
    overworld.connect(blaiseend, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_018.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_018.value, world.player) & (state.count(enums.KeeperProgressiveName.PROGRESSIVE_LEVEL_CAP.value, world.player) >= 5) & state.has_group("Creatures", world.player, count=10))
    blaiseend.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_018.value})")
    overworld.connect(mistle, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_019.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_019.value, world.player))
    mistle.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_019.value})")
    overworld.connect(skybirdtrill, f"{enums.OVERWORLD_CONNECT}{enums.KeeperLevelName.LEVEL_020.value}", lambda state: state.has(enums.KeeperLevelName.LEVEL_020.value, world.player) & (state.count(enums.KeeperProgressiveName.PROGRESSIVE_LEVEL_CAP.value, world.player) >= 5) & state.has_group("Creatures", world.player, count=10))
    skybirdtrill.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperLevelName.LEVEL_020.value})")
    
    for room in enums.KeeperRoomName:
        label = f"{enums.BUILD}{room}"
        room_region = world.get_region(label)
        in_game.connect(room_region, f"{enums.IN_GAME} - {label}", lambda state: state.has(room, world.player))

    if world.options.IncludeImpsInPool:
        label = f"{enums.ATTRACT}{enums.KeeperImpName}"
        creature_region = world.get_region(label)
        in_game.connect(creature_region, f"{enums.IN_GAME} - {label}", lambda state: state.has(enums.KeeperImpName, world.player))

    if world.options.secret_levels:
        secret1 = world.get_region(get_val(enums.KeeperSecretLevelName.LEVEL_100.value))
        secret2 = world.get_region(get_val(enums.KeeperSecretLevelName.LEVEL_101.value))
        secret3 = world.get_region(get_val(enums.KeeperSecretLevelName.LEVEL_102.value))
        secret4 = world.get_region(get_val(enums.KeeperSecretLevelName.LEVEL_103.value))
        secret5 = world.get_region(get_val(enums.KeeperSecretLevelName.LEVEL_104.value))
        secret6 = world.get_region(get_val(enums.KeeperSecretLevelName.LEVEL_105.value))
        overworld.connect(secret1, f"{enums.OVERWORLD_CONNECT}{enums.KeeperSecretLevelName.LEVEL_100.value}", lambda state: state.has(enums.KeeperSecretLevelName.LEVEL_100.value, world.player))
        overworld.connect(secret2, f"{enums.OVERWORLD_CONNECT}{enums.KeeperSecretLevelName.LEVEL_101.value}", lambda state: state.has(enums.KeeperSecretLevelName.LEVEL_101.value, world.player))
        overworld.connect(secret3, f"{enums.OVERWORLD_CONNECT}{enums.KeeperSecretLevelName.LEVEL_102.value}", lambda state: state.has(enums.KeeperSecretLevelName.LEVEL_102.value, world.player))
        overworld.connect(secret4, f"{enums.OVERWORLD_CONNECT}{enums.KeeperSecretLevelName.LEVEL_103.value}", lambda state: state.has(enums.KeeperSecretLevelName.LEVEL_103.value, world.player))
        overworld.connect(secret5, f"{enums.OVERWORLD_CONNECT}{enums.KeeperSecretLevelName.LEVEL_104.value}", lambda state: state.has(enums.KeeperSecretLevelName.LEVEL_104.value, world.player))
        overworld.connect(secret6, f"{enums.OVERWORLD_CONNECT}{enums.KeeperSecretLevelName.LEVEL_105.value}", lambda state: state.has(enums.KeeperSecretLevelName.LEVEL_105.value, world.player))
        secret1.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperSecretLevelName.LEVEL_100.value})")
        secret2.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperSecretLevelName.LEVEL_101.value})")
        secret3.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperSecretLevelName.LEVEL_102.value})")
        secret4.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperSecretLevelName.LEVEL_103.value})")
        secret5.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperSecretLevelName.LEVEL_104.value})")
        secret6.connect(in_game, f"{enums.IN_GAME} ({enums.KeeperSecretLevelName.LEVEL_105.value})")

    # You can then connect the Entrance to the target region.


    # An even easier way is to use the region.connect helper.


    # The region.connect helper even allows adding a rule immediately.
    # We'll talk more about rule creation in the set_all_rules() function in rules.py.
  

    # Some Entrances may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    # In this case, we previously created an extra "Top Middle Room" region that we now need to connect to Overworld.

