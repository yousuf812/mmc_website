
(function () {
    "use strict";

    const fieldNames = [
        "priorities",
        "project_sectors",
        "delivery_approaches",
        "project_sdgs"
    ];

    function syncDjangoSelectBox(select) {
        if (
            !window.SelectBox ||
            !SelectBox.cache ||
            !Array.isArray(SelectBox.cache[select.id])
        ) {
            return;
        }

        const cache = SelectBox.cache[select.id];
        const visibleValues = Array.from(select.options).map(
            option => String(option.value)
        );

        const cacheMap = new Map(
            cache.map(item => [String(item.value), item])
        );

        const orderedVisible = visibleValues
            .map(value => cacheMap.get(value))
            .filter(Boolean);

        const hiddenItems = cache.filter(
            item => !visibleValues.includes(String(item.value))
        );

        SelectBox.cache[select.id] = [
            ...orderedVisible,
            ...hiddenItems
        ];
    }

    function moveSelected(select, direction) {
        const selected = Array.from(select.options).filter(
            option => option.selected
        );

        if (!selected.length) {
            return;
        }

        if (direction === "up") {
            selected.forEach(option => {
                const previous = option.previousElementSibling;

                if (previous && !previous.selected) {
                    select.insertBefore(option, previous);
                }
            });
        } else {
            selected.reverse().forEach(option => {
                const next = option.nextElementSibling;

                if (next && !next.selected) {
                    select.insertBefore(next, option);
                }
            });
        }

        syncDjangoSelectBox(select);
    }

    function createButton(label, title, callback) {
        const button = document.createElement("button");

        button.type = "button";
        button.textContent = label;
        button.title = title;
        button.className = "button";
        button.style.margin = "5px 5px 5px 0";

        button.addEventListener("click", callback);

        return button;
    }

    function initialiseOrderedSelector(fieldName) {
        const selectedBox = document.getElementById(
            `id_${fieldName}_to`
        );

        if (!selectedBox) {
            return;
        }

        if (selectedBox.dataset.orderControlsAdded === "true") {
            return;
        }

        selectedBox.dataset.orderControlsAdded = "true";

        const controls = document.createElement("div");
        controls.className = "project-order-controls";
        controls.style.marginTop = "8px";

        const upButton = createButton(
            "↑ Move up",
            "Move selected items up",
            () => moveSelected(selectedBox, "up")
        );

        const downButton = createButton(
            "↓ Move down",
            "Move selected items down",
            () => moveSelected(selectedBox, "down")
        );

        controls.appendChild(upButton);
        controls.appendChild(downButton);

        selectedBox.insertAdjacentElement("afterend", controls);
    }

    function initialiseAll() {
        fieldNames.forEach(initialiseOrderedSelector);
    }

    document.addEventListener("DOMContentLoaded", initialiseAll);

})();
