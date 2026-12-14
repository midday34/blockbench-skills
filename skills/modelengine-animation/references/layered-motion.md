# Continuous motion under a one-shot action

If a loop can be interrupted at any phase, matching the action to frame zero only solves one entry. Keep the loop running. For each independent rotor insert an empty parent at the original pivot. Move the idle tracks to that parent, preserving the child's world rest pose, existing references and attachments. Put the additional turn or pulse on the original child. A common carrier can serve several parts with identical motion.

Use neutral local translation, identity rotation and unit scale on the action at entry and exit. For zero added velocity repeat those values one tick inside each end. A turn may end at 360 degrees times an integer. Retain intermediate keys so playback preserves direction. Check tilted axes, nonuniform inherited scale and local rotation order. Avoid competing keys on one channel unless the composition rule is known.

Export a loop and a non-override one-shot. Check that empty carriers survive export and that empty tracks do not reset other channels. Count total bones and visible parts separately. Additional transform nodes still incur evaluation cost. Profile representative instances before estimating runtime impact.

Compare the composed entry and exit to the running loop at the same times. Sweep every possible start tick where practical using [transition sampling](../../blockbench-validation/references/offline.md#transitions). Confirm playback in the target viewer.
