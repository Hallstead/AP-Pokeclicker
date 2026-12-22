export const multiplierItemEffects = {
    506: { key: 'roaming_encounter_multiplier', delta: 1 },
    507: { key: 'roaming_encounter_multiplier', delta: -1 },
    508: { key: 'pokedollar_multiplier', delta: 1 },
    509: { key: 'pokedollar_multiplier', delta: -1 },
    510: { key: 'dungeon_token_multiplier', delta: 1 },
    511: { key: 'dungeon_token_multiplier', delta: -1 },
    512: { key: 'quest_point_multiplier', delta: 1 },
    513: { key: 'quest_point_multiplier', delta: -1 },
    514: { key: 'diamond_multiplier', delta: 1 },
    515: { key: 'diamond_multiplier', delta: -1 },
    516: { key: 'farm_point_multiplier', delta: 1 },
    517: { key: 'farm_point_multiplier', delta: -1 },
    518: { key: 'contest_token_multiplier', delta: 1 },
    519: { key: 'contest_token_multiplier', delta: -1 },
    520: { key: 'exp_multiplier', delta: 1 },
    521: { key: 'exp_multiplier', delta: -1 },
    522: { key: 'egg_step_multiplier', delta: 1 },
    523: { key: 'egg_step_multiplier', delta: -1 },
    524: { key: 'wanderer_appearance_multiplier', delta: 1 },
    525: { key: 'wanderer_appearance_multiplier', delta: -1 },
} as const;

export type MultiplierOption = typeof multiplierItemEffects[keyof typeof multiplierItemEffects]['key'];
export type MultiplierOptions = {
    [Key in MultiplierOption as `${Key}_starting_value`]: number
} & {
    [Key in MultiplierOption as `${Key}_ending_value`]: number
};

export function effectiveMultiplier(
    options: MultiplierOptions,
    key: MultiplierOption,
    progressiveItems: number,
    regressiveItems: number,
): number {
    return options[`${key}_starting_value`] + progressiveItems - regressiveItems;
}
