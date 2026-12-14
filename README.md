# Segment Anything (SAM)

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/Segment-Anything-SAM/blob/main/notebooks/SegmentAnything_Experiment.ipynb)

## Overview

Produces object masks from a user-provided point prompt, demonstrating promptable segmentation without task-specific fine-tuning.

- **Task:** Promptable image segmentation
- **Pretrained checkpoint:** `facebook/sam-vit-base`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/Segment-Anything-SAM/blob/main/notebooks/SegmentAnything_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Qualitative sample observation (one positive point)

A recorded run used the shared golden-retriever sample image and one positive point near the center of the image. The displayed SAM overlay highlights the dog as the selected foreground object, while most of the surrounding scene remains outside the mask.

- **Prompt:** One positive point near the image center.
- **Observed output:** A visible object mask over the dog in the supplied run.
- **Checkpoint loading:** The screenshot shows the 375 MB model weights downloaded and all 314 weight-loading steps completed.
- **Mask-area metric:** The notebook prints the predicted mask area, but its numeric value is not visible in the supplied screenshot, so no percentage is reported here.
- **Run reference:** [Saved SAM notebook Gist](https://gist.github.com/JohnJoel4/b5843828142bcfa2278546ffe8212010)

**Interpretation:** This is a qualitative single-image example, not a segmentation benchmark. It does not establish mask accuracy or boundary quality across a dataset. A quantitative evaluation would require ground-truth masks and metrics such as intersection over union (IoU) or Dice score.

**Runtime note:** The run displayed a warning about making unauthenticated requests to the model hub. The checkpoint nevertheless downloaded and loaded in the shown run. An authentication token can be configured privately in Colab when higher hub request limits are needed; never paste a token into a public notebook or commit it to GitHub.

## Limitations

SAM segments around a prompt; point coordinates and prompt placement matter. A centre-point example may select the wrong object in a different image.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook contains a reproducible promptable-segmentation workflow. A qualitative single-image observation is documented below; quantitative segmentation evaluation remains future work.
