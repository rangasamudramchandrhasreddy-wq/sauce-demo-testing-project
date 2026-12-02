# Manual Test Cases

These are test instructions, not execution results. Update the status and evidence only after performing each case on the target environment.

| ID | Scenario | Steps | Expected result | Status |
|---|---|---|---|---|
| MAN-LOGIN-01 | Successful login | Open SauceDemo; enter `standard_user` / `secret_sauce`; select **Login**. | Products inventory page is displayed. | Not run |
| MAN-LOGIN-02 | Invalid password | Open SauceDemo; enter `standard_user` and an incorrect password; select **Login**. | Login is rejected and an explanatory error is displayed. | Not run |
| MAN-LOGIN-03 | Locked-out account | Open SauceDemo; enter `locked_out_user` / `secret_sauce`; select **Login**. | Login is rejected with a locked-out message. | Not run |
| MAN-CART-01 | Add an item | Log in as `standard_user`; add Sauce Labs Backpack; open the cart. | Cart displays Sauce Labs Backpack and a quantity of 1. | Not run |
| MAN-CART-02 | Remove an item | Add Sauce Labs Backpack and open the cart; select **Remove**. | Cart no longer displays the item. | Not run |
| MAN-CHECKOUT-01 | Complete checkout | Log in; add an item; open cart; select **Checkout**; provide first name, last name, and postal code; continue and finish. | Order confirmation is displayed. | Not run |

## Execution record

| Date | Tester | Environment / browser | Cases run | Result / evidence |
|---|---|---|---|---|
| — | — | — | — | No manual execution recorded yet. |
