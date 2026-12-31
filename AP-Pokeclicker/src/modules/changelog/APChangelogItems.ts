import Changelog, { changelogType } from './Changelog';
import ChangelogUpdate from './ChangelogUpdate';

/**
 * Add your changes to the top of the changelog. Please do not increase the version number.
 *
 * MAJOR - Will stay at 0 during development, 1 after the first public release.
 * REGION - Will increment for each new region added to AP.
 * MINOR - Will increment for added features or significant changes to a feature.
 * PATCH - Increment for small changes, bugfixes, UI changes.
 */
const APChangelogItems = [
    // note that month is 0 indexed
    // v0.2.4
    new ChangelogUpdate('v0.2.4', new Date(2026, 11, 30)),
    new Changelog(changelogType.NEW, 'Added ShinySanity'),

    // v0.2.3.3
    new ChangelogUpdate('v0.2.3.3', new Date(2026, 11, 28)),
    new Changelog(changelogType.CHANGE, 'Level 100 Pokémon can retry level-based evolutions after earning the XP required for level 99 to 100'),
    
    // v0.2.3.2 - just versioned this way this time to bring it back in line with the apworld
    new ChangelogUpdate('v0.2.3.2', new Date(2026, 11, 24)),
    new Changelog(changelogType.NEW, 'Added Egg Step Multiplier.'),
    new Changelog(changelogType.NEW, 'Added Progressive Multipliers.'),
    new Changelog(changelogType.NEW, 'Added Oak Item Level Locations.'),
    new Changelog(changelogType.NEW, 'Added QuestlineSanity Locations.'),
    new Changelog(changelogType.NEW, 'Added BerrySanity Locations and Items.'),
    new Changelog(changelogType.NEW, 'Added GemSanity Locations.'),
    new Changelog(changelogType.CHANGE, 'Pokeballs Auto Catch option now gives Pokeballs a 100% catch rate.'),
    new Changelog(changelogType.CHANGE, 'Victory Road Johto now requires all eight Johto Gym Badges.'),
    new Changelog(changelogType.CHANGE, 'Consolidated Oak Item and Key Item Location definitions into their respective files.'),
    new Changelog(changelogType.CHANGE, 'Changed how scripts are activated, specifically to item reception.'),
    new Changelog(changelogType.CHANGE, 'Pirate Treasure Map questline now uses an apworld chosen dungeon for the first quest.'),
    new Changelog(changelogType.CHANGE, 'Changed item reception to skip notifications for already received items.'),
    new Changelog(changelogType.CHANGE, 'Time Travel script now advances all date driven events.'),
    new Changelog(changelogType.FIXED, 'Fixed disconnect warnings appearing before reconnect fails/succeeds.'),

    // v0.2.3.1
    new ChangelogUpdate('v0.2.3.1', new Date(2026, 11, 13)),
    new Changelog(changelogType.FIXED, 'Fixed missing location send for Gyarados Crew.'),

    // v0.2.3
    new ChangelogUpdate('v0.2.3', new Date(2026, 11, 10), "The Pirate's Life for me!"),
    new Changelog(changelogType.NEW, 'Added Pokeclicker v0.10.26 support.'),
    new Changelog(changelogType.NEW, 'Added AP Pokeclicker changelog.'),
    new Changelog(changelogType.CHANGE, 'Scripts changed to use the new BerryInventory instead of BerryList.'),
    new Changelog(changelogType.CHANGE, 'Infinite Seasonal Events script updated with pirate event.'),
    new Changelog(changelogType.CHANGE, 'Added auto catch wanderers to Simple Auto Farmer script.'),
    new Changelog(changelogType.CHANGE, 'Disconnected notification now has a button to reconnect.'),
    new Changelog(changelogType.CHANGE, 'Made it so all pokemon that do not have a capture location are added to the party when caught.'),
    new Changelog(changelogType.CHANGE, 'Updated auto clicker script to use new interval size and number of intervals settings.'),
    new Changelog(changelogType.FIXED, 'Delayed post-initialized code activation to prevent race conditions.'),
];

export default APChangelogItems;