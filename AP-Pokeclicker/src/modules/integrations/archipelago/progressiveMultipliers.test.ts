import { effectiveMultiplier, MultiplierOptions } from './progressiveMultipliers';

describe('effectiveMultiplier', () => {
    const options: MultiplierOptions = {
        roaming_encounter_multiplier_starting_value: 2,
        roaming_encounter_multiplier_ending_value: 5,
        pokedollar_multiplier_starting_value: 1,
        pokedollar_multiplier_ending_value: 1,
        dungeon_token_multiplier_starting_value: 1,
        dungeon_token_multiplier_ending_value: 1,
        quest_point_multiplier_starting_value: 1,
        quest_point_multiplier_ending_value: 1,
        diamond_multiplier_starting_value: 1,
        diamond_multiplier_ending_value: 1,
        farm_point_multiplier_starting_value: 1,
        farm_point_multiplier_ending_value: 1,
        contest_token_multiplier_starting_value: 1,
        contest_token_multiplier_ending_value: 1,
        exp_multiplier_starting_value: 1,
        exp_multiplier_ending_value: 1,
        egg_step_multiplier_starting_value: 1,
        egg_step_multiplier_ending_value: 1,
    };

    it('starts at the configured value and increases by one per progressive item', () => {
        expect(effectiveMultiplier(options, 'roaming_encounter_multiplier', 0, 0)).toBe(2);
        expect(effectiveMultiplier(options, 'roaming_encounter_multiplier', 2, 0)).toBe(4);
    });

    it('decreases by one per regressive item', () => {
        expect(effectiveMultiplier(options, 'roaming_encounter_multiplier', 0, 1)).toBe(1);
        expect(effectiveMultiplier(options, 'roaming_encounter_multiplier', 1, 2)).toBe(1);
    });
});
