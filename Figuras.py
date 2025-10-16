"""
Created on Thu May 15 19:53:35 2025

@author: Nico Alvez

I want to make a library with common arguments I use to plot, so that all my graphs are more beautiful without
extra effort :)

Nice to remember:
to have all None and then change values  --  np.full((8, 8), None, dtype=object)

"""

import numpy as np
import matplotlib.pyplot as plt
from holoviews.plotting.bokeh.styles import font_size
from matplotlib.colors import Normalize
from matplotlib.ticker import MaxNLocator
import types
import os


def lower_odd(n):
    if int(n) % 2 == 1:
        return int(n)
    else:
        return int(n) - 1


def counter_axes(i, ncols):
    y_axes = i % ncols
    x_axes = i // ncols
    return x_axes, y_axes


def get_ncols_nrows_from_length(length, prefered_ncol=4):
    if length <= prefered_ncol:
        ncols = 1
        nrows = length
    else:
        ncols = length // prefered_ncol + 1
        nrows = round(length / ncols)
    return ncols, nrows


line_kwargs = {
    'alpha': 0.8,
    'linewidth': 3,
    'linestyle': '-.'
}

point_kwargs = {
    'alpha': 0.8,
    'markersize': 12,
    'marker': '.',
    'linestyle': ' '
}


class PlotConfig:
    def __init__(self, Title: str = '', ncols: int = 1, nrows: int = 1,
                 plot_size: tuple = (10, 6), n_ticks: int = 7,
                 fs: float = 15, fs2: float = 12, ft: float = 15,
                 **fig_kwargs):

        self.plot_size = plot_size  # Default size x axes of plots
        self.ncols = ncols
        self.nrows = nrows
        self.n_ticks = n_ticks  # Default fontsize for ticks
        self.fs = fs  # Default fontsize for labels
        self.fs2 = fs2  # Default fontsize for legend
        self.ft = ft  # Default fontsize for ticks
        self.Title = Title

        self.fig, self.ax = plt.subplots(figsize=[self.plot_size[0], self.plot_size[1]], ncols=ncols, nrows=nrows,
                                         squeeze=False, **fig_kwargs)
        self.fig.suptitle(Title, fontsize=self.fs)

    @property
    def axes(self):
        return self.ax.flatten()

    def features(
            self, label_x: str, label_y: str, color: str = 'grey',
            x_ticks: list | None = None, y_ticks: list | None = None,
            x_ticks_color: str | None = None, y_ticks_color: str | None = None,
            add_lbl: bool = True, position: str = 'best', boxeo: tuple | None = None,
            cols_lgnd: int = 1, savefig: bool = False
    ):
        """

        plots something really cool

        :param label_x: the x label
        :param label_y:
        :param color:
        :param x_ticks:
        :param y_ticks:
        :param x_ticks_color:
        :param y_ticks_color:
        :param add_lbl:
        :param position:
        :param boxeo:
        :param cols_lgnd:
        :param savefig:
        :return:
        """

        plt.xlabel(label_x, fontsize=self.fs)
        plt.ylabel(label_y, fontsize=self.fs)

        if x_ticks is not None or x_ticks_color is not None:
            plt.xticks(x_ticks, fontsize=self.ft, color=x_ticks_color)
        else:
            plt.xticks(fontsize=self.ft)
        if y_ticks is not None or y_ticks_color is not None:
            plt.yticks(y_ticks, fontsize=self.ft, color=y_ticks_color)
        else:
            plt.yticks(fontsize=self.ft)

        if add_lbl:
            plt.legend(loc=position, fontsize=self.fs2, ncol=cols_lgnd, fancybox=True, shadow=True,
                       bbox_to_anchor=boxeo)

        plt.grid(True, color=color, linestyle='-.', linewidth=0.5, alpha=0.6)
        plt.show()
        if savefig:
            plt.savefig(self.Title + '.pdf', format='pdf')

    def subplot_features(
            self, label: list | None = None, color: str = 'grey',
            add_lbl: bool = True, position: str = 'best', boxeo: tuple | None = None,
            cols_lgnd: int = 1, savefig: bool = False
    ):

        for i, axs in enumerate(self.fig.axes):
            if label is not None:
                if label[i][0] is not None:
                    axs.set_xlabel(label[i][0], fontsize=self.fs)
                if label[i][1] is not None:
                    axs.set_ylabel(label[i][1], fontsize=self.fs)
            axs.tick_params(axis='both', labelsize=self.ft)
            axs.minorticks_on()

            if add_lbl:
                axs.legend(loc=position, fontsize=self.fs2, ncol=cols_lgnd, fancybox=True, shadow=True,
                           bbox_to_anchor=boxeo)

            axs.grid(True, color=color, linestyle='-.', linewidth=0.5, alpha=0.6)

        plt.show()
        if savefig:
            plt.savefig(self.Title + '.pdf', format='pdf')

    def plot_2D(
            self, data, x_axes, y_axes, color='plasma',
            label_x='', label_y='', label_data='',
            savefig: bool = False, **kwargs):
        # Give some flexibility to get any input
        if isinstance(data, types.FunctionType):
            data_plot = np.zeros([len(y_axes), len(x_axes)])
            for i, x in enumerate(x_axes):
                for j, y in enumerate(y_axes):
                    data_plot[j, i] = data(x, y)

        else:
            data_plot = np.transpose(data)

        # Create Plot
        ax = self.ax if hasattr(self.ax, "pcolormesh") else self.ax.flat[0]
        pcm = ax.pcolormesh(x_axes, y_axes, data_plot, cmap=color, shading='auto', **kwargs)

        # Edit ColorBar
        cbar = self.fig.colorbar(pcm, ax=self.ax)
        cbar.set_label(label=label_data, size=self.ft)
        cbar.ax.tick_params(labelsize=self.ft)
        cbar.locator = MaxNLocator(nbins=lower_odd(self.n_ticks / 1.5), prune=None)
        cbar.minorticks_on()
        cbar.update_ticks()

        ax.set_xlabel(label_x, fontsize=self.fs)
        ax.set_ylabel(label_y, fontsize=self.fs)

        # ticks
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_locator(MaxNLocator(nbins=self.n_ticks, prune='both'))

        ax.tick_params(axis='both', labelsize=self.ft)
        ax.minorticks_on()

        plt.show()
        if savefig:
            plt.savefig(self.Title + '.pdf', format='pdf')

    def merge_subplots(self, axes: list):
        # Merge Axes from [xi, yi] to [xf, yf], bigger axes is [xi, yi]
        xi, yi = axes[0][0], axes[0][1]
        xf, yf = axes[1][0], axes[1][1]

        for i in range(xi, xf + 1):
            for j in range(yi, yf + 1):
                if i != xi or j != yi:
                    self.fig.delaxes(self.ax[i, j])

        # Get positions before expanding
        pos1 = self.ax[xi, yi].get_position()
        pos2 = self.ax[xf, yf].get_position()
        self.ax[xi, yi].set_position([
            pos1.x0,  # Keep original x-start
            pos2.y0,  # Keep original y-start
            pos2.x1 - pos1.x0,  # New width
            pos1.y1 - pos2.y0  # New height
        ])

    def save_figure(self, directory, name, savefig: bool = True):
        if savefig:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, name)
            self.fig.savefig(path + '.pdf', format='pdf')

    def add_side_text(self, text_list: list):

        for i in self.ncols:
            for j in self.nrows:

                if i == 0:
                    self.write_on_axes(-0.35, 0.2, text_list[j][1], i, j, fontsize=self.fs, rotation=90)

                if j == 0:
                    self.write_on_axes(0.2, 1.2, text_list[i][0], i, j, fontsize=self.fs)

    def write_on_axes(self, position: list, text: str, axes: list, **text_kwargs):

        i, j = axes[0], axes[1]
        self.ax[i,j].text(position[0], position[1], text,
                              transform=self.ax[i,j].transAxes, **text_kwargs)