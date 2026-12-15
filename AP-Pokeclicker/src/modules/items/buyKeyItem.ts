import KeyItemType from '../enums/KeyItemType';
import { Currency } from '../GameConstants';
import Item from './Item';
import { ShopOptions } from './types';

export default class BuyKeyItem extends Item {
    item: KeyItemType;
    isPurchased: KnockoutObservable<boolean>;

    constructor(item: KeyItemType, basePrice: number, currency: Currency = Currency.questPoint, options?: ShopOptions, displayName?: string, private locationCheck = false, private silent = false) {
        super(KeyItemType[item], basePrice, currency, { maxAmount: 1, ...options }, displayName);
        this.item = item;
        this.isPurchased =  ko.observable(false);
    }

    get locationId(): number | null {
        if (!this.locationCheck) {
            return null;
        }
        const keyItem = App.game.keyItems.itemList.find(k => k.id === this.item);
        if (!keyItem || keyItem.locationId === null) {
            throw new Error(`Missing location ID for key item ${KeyItemType[this.item]}`);
        }
        return keyItem.locationId;
    }

    totalPrice(amount: number) {
        let amt = amount;
        if (amt > this.maxAmount) {
            amt = this.maxAmount;
        }
        return this.basePrice * amt;
    }

    gain(amt: number) {
        const locationId = this.locationId;
        if (locationId !== null) {
            (window as any).sendLocationCheck(locationId);
            this.isPurchased(true);
        } else {
            for (let i = 0; i < amt; i++) {
                App.game.keyItems.gainKeyItem(this.item, this.silent);
            }
        }
    }

    isSoldOut(): boolean {
        if (this.locationId !== null) {
            return this.isPurchased();
        }
        return App.game.keyItems.hasKeyItem(this.item) && !App.game.keyItems.itemList.find(k => k.id === this.item)?.allowMultipleUnlocks;
    }

    showBagAmount() {
        return false;
    }

    get image(): string {
        return `assets/images/keyitems/${this.name}.png`;
    }

    get description() {
        return App.game.keyItems.itemList[this.item].description;
    }
}
