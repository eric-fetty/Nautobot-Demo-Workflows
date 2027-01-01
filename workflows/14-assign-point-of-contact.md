# 14. Assign a point of contact

## What you'll learn

- An **input group** with a `when` condition. The **New contact** group appears only when **Create New Contact** is picked.
- An **action block** with a `when` condition. The **Apply changes** block runs only when **Apply these changes in Nautobot** is on.
- A step inside a block with its own `when`: `create_contact` runs only for a new contact.
- Before, Main, and Always run at the end, used together with a block.

| Part | Runs when |
| --- | --- |
| Group **New contact** | The point of contact is **Create New Contact** |
| Before: `check_reachable` | Always (simulated, no packets are sent) |
| Main: `plan_contact` | Always. Plans only |
| Block **Apply changes**: `create_contact` | Apply is on, and the contact is new |
| Block **Apply changes**: `assign_contact` | Apply is on, and the new contact was created (or an existing one was picked) |
| Always at the end: `summarize` | Always. Says whether the run planned or recorded |

**Create New Contact** is offered only when Contact is listed under **Offer "Create new" for** in the Workflow Engine settings. The value passed to the workflow is `__create__`.

With Apply off, nothing is written. With Apply on, a new contact is created if needed and a note naming the point of contact is added to the device.

## How to run

1. Run the [lab seed](../README.md#lab-setup) if you have not already.
2. Choose **Run** on **14. Assign a point of contact**.
3. Pick **AMS01** and `ams01-acc-sw01`.
4. **Existing contact, plan only:** pick a contact such as Alex Rivera and leave Apply off. The New contact group stays hidden, and the Apply changes block is skipped.
5. **New contact, plan only:** choose **Create New Contact**. The New contact group appears. Enter a name and run. Still nothing is written.
6. **Apply:** run again with Apply on. With a new contact, `create_contact` and `assign_contact` both run. With an existing contact, only `assign_contact` runs. Check the device's **Notes** tab.

## Next

You have walked the example ladder. In the plugin docs, continue with the tutorial-only topics: Git sync and publish, Preview run, Run Again, run history and cancel, the time-savings dashboard, permissions, and new scripts from the builder.
