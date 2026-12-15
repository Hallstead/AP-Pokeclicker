import { vi } from 'vitest';
import OakItemType from '../enums/OakItemType';
import BoughtOakItem from '../oakItems/BoughtOakItem';
import BuyOakItem from './buyOakItem';

describe('BuyOakItem locations', () => {
    afterEach(() => vi.unstubAllGlobals());

    it('uses the Oak Item location and saves its purchased state', () => {
        const oakItem = new BoughtOakItem(OakItemType.Squirtbottle, 'Squirtbottle', '', '', true, [1, 2],
            1, 1, undefined, undefined, undefined, undefined, 111, [111951]);
        const itemList = [];
        itemList[OakItemType.Squirtbottle] = oakItem;
        const sendLocationCheck = vi.fn();
        vi.stubGlobal('App', { game: { oakItems: { itemList } } });
        vi.stubGlobal('sendLocationCheck', sendLocationCheck);

        const shopItem = new BuyOakItem(OakItemType.Squirtbottle, 5000);
        shopItem.gain(1);

        expect(sendLocationCheck).toHaveBeenCalledExactlyOnceWith(111);
        expect(shopItem.isAvailable()).toBe(false);
        expect(oakItem.toJSON().purchased).toBe(true);

        const restored = new BoughtOakItem(OakItemType.Squirtbottle, 'Squirtbottle', '', '', true, [1, 2]);
        restored.fromJSON(oakItem.toJSON());
        expect(restored.purchased).toBe(true);
    });

    it('marks a checked location as purchased', () => {
        const oakItem = new BoughtOakItem(OakItemType.Squirtbottle, 'Squirtbottle', '', '', true, [1, 2]);
        const itemList = [];
        itemList[OakItemType.Squirtbottle] = oakItem;
        vi.stubGlobal('App', { game: { oakItems: { itemList } } });

        const shopItem = new BuyOakItem(OakItemType.Squirtbottle, 5000);
        shopItem.markPurchased();

        expect(shopItem.isAvailable()).toBe(false);
    });

    it('does not send an invalid location when no location is configured', () => {
        const oakItem = new BoughtOakItem(OakItemType.Squirtbottle, 'Squirtbottle', '', '', true, [1, 2]);
        const itemList = [];
        itemList[OakItemType.Squirtbottle] = oakItem;
        const sendLocationCheck = vi.fn();
        vi.stubGlobal('App', { game: { oakItems: { itemList } } });
        vi.stubGlobal('sendLocationCheck', sendLocationCheck);

        const shopItem = new BuyOakItem(OakItemType.Squirtbottle, 5000);
        shopItem.gain(1);

        expect(sendLocationCheck).not.toHaveBeenCalled();
        expect(shopItem.isAvailable()).toBe(false);
    });
});
