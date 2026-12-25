///<reference path="../towns/TownContent.ts"/>

class Shop extends TownContent {
    private itemAppearances = new Map<Item, { image: string, displayName?: string, description?: string }>();

    public makeAPItem(item: Item): void {
        this.setItemAppearance(item, 'assets/images/keyitems/AP_logo.png', 'AP Item', 'Buy this to check the AP location associated with this purchase.');
    }

    public setItemAppearance(item: Item, image: string, displayName?: string, description?: string): void {
        this.itemAppearances.set(item, { image, displayName, description });
    }

    public itemImage(item: Item): string {
        return this.itemAppearances.get(item)?.image ?? item.image;
    }

    public itemDisplayName(item: Item): string {
        return this.itemAppearances.get(item)?.displayName ?? item.displayName;
    }

    public itemTooltip(item: Item): string {
        if (this.itemAppearances.get(item)?.displayName === undefined) {
            return item.shopTooltip;
        }
        if (!this.itemAppearances.get(item)?.description && !item.description && !item.showBagAmount()) {
            return '';
        }
        let tooltip = `<u>${this.itemDisplayName(item)}:</u>`;
        const description = this.itemAppearances.get(item)?.description ?? item.description;
        if (description) {
            tooltip += `<br/>${description}`;
        }
        if (item.showBagAmount()) {
            tooltip += `<br/><br/>In Bag: ${item.getBagAmount().toLocaleString('en-US')}`;
        }
        return tooltip;
    }

    public cssClass() {
        return 'btn btn-secondary';
    }
    public text(): string {
        return this.name ?? 'Poké Mart';
    }
    public isVisible(): boolean {
        if (!super.isVisible()) {
            return false;
        }
        return !(this.hideBeforeUnlocked && !this.isUnlocked());
    }
    public replaceAPItemNames() {
        let chain = Promise.resolve();    // Start empty chain

        for (const item of this.items) {
            chain = chain.then(() =>
                (window as any).scoutShopItem(item, this.itemAppearances.get(item)?.displayName !== undefined)
                    .then((name: string) => {
                        if (name) {
                            const appearance = this.itemAppearances.get(item);
                            if (appearance) {
                                appearance.displayName = name;
                            } else {
                                item.displayName = name;
                            }
                        }
                    })
            );
        }
        return chain;
    }
    public onclick(): void {
        const chain = this.replaceAPItemNames();

        // After ALL async renames:
        chain.then(() => {
            ShopHandler.showShop(this);
            $('#shopModal').modal('show');
        });
    }

    public tooltip = 'Visit shops to buy items.';
    constructor(
        public items: Item[],
        public name: string | undefined = undefined,
        requirements: (Requirement | OneFromManyRequirement)[] = [],
        private hideBeforeUnlocked = false
    ) {
        super(requirements);
    }

    public areaStatus() {
        const itemStatusArray = super.areaStatus();
        if (itemStatusArray.includes(areaStatus.locked)) {
            return [areaStatus.locked];
        }
        const pokemon = this.items.filter(i => i instanceof PokemonItem).map(i => i.type);
        itemStatusArray.push(...MapHelper.getPokemonAreaStatus(pokemon));
        return itemStatusArray;
    }

    get displayName() {
        if (this.name) {
            return this.name;
        }
        if (!this.parent) {
            return 'Poké Mart';
        }
        return `Poké Mart ${this.parent.name}`;
    }

    public amountInput = () => $('#shopModal').find('input[name="amountOfItems"]');
}
