import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { createContext, runInContext } from 'node:vm';
import { beforeEach, describe, expect, it, vi } from 'vitest';

const script = readFileSync(join('src', 'libs', 'enhancedautoclicker.user.js'), 'utf8');

describe('Archipelago auto clicker intervals', () => {
    let clicker;
    let flags;
    let listeners;
    let context;
    let toggleAutoClickerLoop;

    beforeEach(() => {
        document.body.innerHTML = '<input id="auto-click-rate" type="range"><div id="auto-click-rate-info"></div>';
        localStorage.clear();
        flags = { enhancedAutoClickerProgressive: 0 };
        listeners = {};
        const observable = (initial) => {
            let value = initial;
            return (...args) => {
                if (args.length) value = args[0];
                return value;
            };
        };
        context = createContext({
            window: {
                APFlags: flags,
                addEventListener: (name, listener) => { listeners[name] = listener; },
                epheniaScriptInitializers: {},
            },
            document,
            HTMLInputElement,
            localStorage,
            console,
            ko: { observable, pureComputed: (fn) => fn },
            baseLootTierChance: {},
            App: { isUsingClient: true },
            clearInterval: vi.fn(),
            setInterval: vi.fn(),
            Preload: { hideSplashScreen() {} },
            $: () => ({ ready() {} }),
        });
        runInContext(`${script}\nthis.testClicker = EnhancedAutoClicker;`, context);
        clicker = context.testClicker;
        toggleAutoClickerLoop = clicker.toggleAutoClickerLoop;
        clicker.toggleAutoClickerLoop = vi.fn();
    });

    it('uses the original defaults when options are absent', () => {
        clicker.applyAutoclickerProgressiveFromFlag();
        expect(clicker.ticksPerSecond).toBe(20);
        expect(clicker.maxClickMultiplier).toBe(5);
    });

    it('uses the configured number of intervals for the non-progressive maximum', () => {
        flags.options = { auto_clicker_interval_size: 7, auto_clicker_num_intervals: 3, progressive_autoclicker: 0 };
        clicker.autoClickMultiplier = 5;
        listeners['ap:flag-changed']({ detail: { key: 'options' } });
        expect(clicker.ticksPerSecond).toBe(7);
        expect(clicker.maxClickMultiplier).toBe(3);
        expect(clicker.autoClickMultiplier).toBe(3);
        expect(document.getElementById('auto-click-rate').max).toBe('3');
        expect(document.getElementById('auto-click-rate-info').textContent).toBe('Click Attack Rate: 21/s');
    });

    it('allows progressive upgrades beyond the configured maximum', () => {
        flags.options = { auto_clicker_interval_size: 10, auto_clicker_num_intervals: 5, progressive_autoclicker: 1, include_scripts_as_items: 1 };
        clicker.autoClickState(true);
        clicker.applyAutoclickerProgressiveFromFlag();
        expect(clicker.maxClickMultiplier).toBe(1);
        flags.enhancedAutoClickerProgressive = 7;
        listeners['ap:flag-changed']({ detail: { key: 'enhancedAutoClickerProgressive', value: 7 } });
        expect(clicker.maxClickMultiplier).toBe(7);
        expect(clicker.autoClickMultiplier).toBe(7);
        expect(document.getElementById('auto-click-rate').max).toBe('7');
        expect(document.getElementById('auto-click-rate-info').textContent).toBe('Click Attack Rate: 70/s');
        expect(clicker.toggleAutoClickerLoop).toHaveBeenCalled();
    });

    it('does not restrict scripts granted without item unlocks', () => {
        flags.options = { auto_clicker_interval_size: 10, auto_clicker_num_intervals: 2, progressive_autoclicker: 1, include_scripts_as_items: 0 };
        clicker.applyAutoclickerProgressiveFromFlag();
        expect(clicker.maxClickMultiplier).toBe(2);
    });

    it('uses the configured interval for the loop and the selected multiplier for attacks', () => {
        flags.options = { auto_clicker_interval_size: 10, auto_clicker_num_intervals: 5, progressive_autoclicker: 0 };
        clicker.autoClickMultiplier = 3;
        clicker.applyAutoclickerProgressiveFromFlag();
        clicker.autoClickState(true);
        clicker.resetCalculator = vi.fn();
        clicker.overrideClickAttack = vi.fn();
        clicker.toggleAutoClickerLoop = toggleAutoClickerLoop;
        clicker.toggleAutoClickerLoop();
        expect(context.setInterval.mock.calls[0][1]).toBe(100);
        expect(clicker.overrideClickAttack).toHaveBeenCalledWith(3);
    });
});
