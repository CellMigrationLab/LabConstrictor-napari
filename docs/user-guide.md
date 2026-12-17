# Install the napari plugin

Run the tools of your LabConstrictor apps from napari: one panel lists every installed app, you pick a tool, and its results come back as napari layers and tables.

![napari with the LabConstrictor tools panel: nuclei segmented by the StarDist2D app, shown as labels, outlines and a table](https://raw.githubusercontent.com/CellMigrationLab/LabConstrictor-napari/main/docs/img/napari-stardist.png)

## What you need

- [napari](https://napari.org), running on **Python 3.11 or newer** with a Qt6 backend (`napari[pyqt6]` or `napari[pyside6]`; PyQt5 is not tested).
- At least one LabConstrictor app that works in napari. The [App Centre](https://cellmigrationlab.github.io/LabConstrictor-Site/apps/?host=napari) lists them. Installing the app and installing this plugin are two separate steps: the app's installer registers the app on your computer, which is how the plugin finds it.

## Install

The plugin is on [PyPI](https://pypi.org/project/napari-labconstrictor/) as `napari-labconstrictor`. The current version is 0.1.0a5 (release `v0.1.0-alpha.5`), which installs LabConstrictor-Tools 0.3.0a6, a package it needs, with it.

1. **Open the Python environment you start napari from.** Open a terminal (on Windows, the Anaconda Prompt or Miniforge Prompt if you use conda). If you start napari after `conda activate <name>`, or after activating a virtual environment, activate that environment first:

   ```bash
   conda activate <name>
   ```

   If you do not have one yet, create an environment with Python 3.11 or newer and activate it, for example with conda:

   ```bash
   conda create -n napari-env python=3.12
   conda activate napari-env
   ```

   If you installed napari with its desktop installer, use [Install from the plugin manager](#install-from-the-plugin-manager) below instead.

2. **Install napari and the plugin.** In that environment, run:

   ```bash
   pip install "napari[pyqt6]" napari-labconstrictor
   ```

   If napari is already installed there, `pip install napari-labconstrictor` is enough.

3. **Restart napari.** Close every napari window, then start napari again from the same environment:

   ```bash
   napari
   ```

### Install from the plugin manager

If you installed napari with its desktop installer, or prefer not to use a terminal:

1. In napari, choose **Plugins > Install/Uninstall Plugins...**.
2. At the bottom of the window, in the field next to **Install**, type `napari-labconstrictor`. If the **Install** button has an arrow next to it, click the arrow and choose **PyPI** first.
3. Click **Install**, wait until it says it is done, then close and restart napari.

The plugin is not in the plugin manager's list yet: the list shows only final versions, and the plugin's first final version will be 0.1.0. Until then, type its name as above.

### Update

In the same environment, run:

```bash
pip install -U napari-labconstrictor labconstrictor-tools
```

Then restart napari. This updates the plugin and LabConstrictor-Tools together. `pip show napari-labconstrictor` tells which version you have.

## Open it

1. Open an image in napari.
2. Choose **Plugins > LabConstrictor tools**. The panel lists the apps installed on your computer.
3. Pick an app, then a tool. The form shows the tool's settings; hover over an **ⓘ** to read what a setting means.
4. Choose the image and press **Run**.

![The LabConstrictor tools panel in napari, showing the form of a tool](https://raw.githubusercontent.com/CellMigrationLab/LabConstrictor-napari/main/docs/img/napari-form.png)

## What you get back

- **Layers.** Images, labels, points and outlines appear as new layers, drawn on top of the image they came from.
- **Tables** open in a dock below the viewer.
- **Messages and values** appear under the Run button.
- **Nothing found** is shown as a notice, not as an error.
- **Files the tool wrote** are kept in a folder under `~/.labconstrictor/results`, and the line under the Run button shows its path.
- **Only the newest 20 result folders are kept**, older ones are deleted automatically. Copy a result you want to keep to a folder of your own (or save the layer from napari) before it gets old.

Very large results are not shown in full: an image over 4 GiB is not loaded, a table shows at most 100 000 rows and at most 50 000 outlines are drawn. The tool's own files hold everything.

> [!TIP]
> **Good to know.**
>
> - An image input takes an open layer or a file. If you give both, the file is used. TIFF and OME-TIFF files always work; other formats work only if the app can read them.
> - A pixel-size setting is filled in from the image when the image says its pixel size. If it does not, the field stays empty and you type the value in micrometres.
> - A progress bar and a **Cancel** button are there while a tool runs. Changing layers while it runs does not change the run: it uses what was selected when you pressed **Run**.
> - **Copy as command** gives you the last run as a terminal command or a Python snippet, to repeat it outside napari. If an input was a layer you never saved, save it first.
> - If you install another app while napari is open, press **Rescan apps**.

## Check that it worked

1. Install the [Playground](https://cellmigrationlab.github.io/LabConstrictor-Site/apps/labconstrictor-playground/) app.
2. In napari, choose **Plugins > LabConstrictor tools**. If the panel was already open, press **Rescan apps**.
3. Pick **LabConstrictor Playground**, then its **Feature tour** tool. Do not choose an image: the tool makes its own small demo image.
4. Press **Run**.

You should get a labels layer, outlines, points, a table, and the message "Found 16 blob(s) (the built-in demo image)." under the Run button.

## If something does not work

- **pip says "No matching distribution found for napari-labconstrictor".** The environment's Python is older than 3.11. Check with `python --version`, and create a new environment with Python 3.11 or newer (step 1 of Install).
- **The app list says "(none registered)".** No LabConstrictor app is installed yet, or the app does not offer its tools in napari. Install an app, then press **Rescan apps**.
- **A run fails.** The line under the Run button says what failed; **Details…** shows the full report.
- **The run is refused because the image has no pixel size.** The image does not say how big a pixel is (or only says napari's default `pixel`). Type the pixel size in micrometres in the field, then press **Run** again.
- **A 2D tool refuses your image ("must be a 2D image (YX)").** The image is a stack (Z, time or several channels). Give the tool a single 2D image instead, for example one plane saved as its own file.
- **The results were not drawn and the message says the layer "is no longer open".** You closed or replaced the image while the tool ran. The results are in the folder the message names.
- **A warning says the plugin is too old for an app.** Update the plugin ([Update](#update)). If the app requires the newer version, Run stays refused until you do.
- **You want to know which apps are found, and why one is skipped.** Run `labconstrictor-tools doctor` in a terminal, in napari's environment.
- **You want to report a bug.** `labconstrictor-tools support-bundle` makes a zip file with the log; attach it to an [issue](https://github.com/CellMigrationLab/LabConstrictor-napari/issues). The log itself is `~/.labconstrictor/logs/labconstrictor.log`.

How the form is built, where results are placed and what is saved to disk: the [napari plugin reference](https://cellmigrationlab.github.io/LabConstrictor-Site/guides/napari-reference/). Source code and issues: [LabConstrictor-napari](https://github.com/CellMigrationLab/LabConstrictor-napari).
