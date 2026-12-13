import Changelog, { changelogType } from './Changelog';
import ChangelogUpdate from './ChangelogUpdate';

/**
 * Add your changes to the top of the changelog. Please do not increase the version number.
 *
 * MAJOR - Will stay at 0 during development, 1 after the first public release.
 * MINOR - Will increment for each feature refactor or large changes to a feature. Primarily this will be new regions added to AP.
 * PATCH - Increment for small changes, bugfixes, UI changes.
 */
const APChangelogItems = [
    // note that month is 0 indexed
    new ChangelogUpdate('v0.2.4', new Date(2026, 11, 10)),
    new Changelog(changelogType.NEW, 'Added Egg Step Multiplier.'),
    new Changelog(changelogType.NEW, 'Added Progressive Multipliers.'),

    // v0.2.3
    new ChangelogUpdate('v0.2.3', new Date(2026, 11, 10)),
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