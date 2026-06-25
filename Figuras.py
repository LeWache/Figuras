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
        nrows = round(length / ncols + 1e-3)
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

sub_plot_kwargs = {
    "left"   : 0.15,    # left margin (0–1 as fraction of figure width)
    "right"  : 0.95,    # right margin
    "bottom" : 0.15,     # bottom margin
    "top"    : 0.9,     # top margin
    "wspace" : 0.35,    # width space between columns
    "hspace" : 0.55      # height space between rows
}


class PlotConfig:
    def __init__(self, Title: str = '', ncols: int = 1, nrows: int = 1,
                 plot_size: tuple = (10, 6), n_ticks: int = 7,
                 fs: float = 15, fs2: float = 12, ft: float = 15,
                 lt: float = 10, wt: float =1.5,
                 factor_x_dist=.2, factor_y_dist=.2,
                 **fig_kwargs: dict):

        self.plot_size = plot_size  # Default size x axes of plots
        self.ncols = ncols
        self.nrows = nrows
        self.n_ticks = n_ticks  # Default fontsize for ticks
        self.fs = fs  # Default fontsize for labels
        self.fs2 = fs2  # Default fontsize for legend
        self.ft = ft  # Default fontsize for ticks
        self.lt = lt
        self.wt = wt

        self.Title = Title

        self.fig, self.ax = plt.subplots(figsize=[self.plot_size[0], self.plot_size[1]], ncols=ncols, nrows=nrows,
                                         squeeze=False, **fig_kwargs)
        self.fig.suptitle(Title, fontsize=self.fs)

        sharex = fig_kwargs.get('sharex', False)
        sharey = fig_kwargs.get('sharey', False)

        if sharex is False:
            sub_plot_kwargs['wspace'] = sub_plot_kwargs['wspace']*(1 + factor_x_dist*(self.ncols-1))
        if sharey is False:
            sub_plot_kwargs['hspace'] = sub_plot_kwargs['hspace']*(1 + factor_y_dist*(self.nrows-1))

        if sharex is True:
            sub_plot_kwargs['wspace'] = sub_plot_kwargs['wspace']*(1 + factor_x_dist*(self.ncols-1)/2)
        if sharey is True:
            sub_plot_kwargs['hspace'] = sub_plot_kwargs['hspace']*(1 + factor_y_dist*(self.nrows-1)/2)

        self.fig.subplots_adjust(**sub_plot_kwargs)


    @property
    def axes(self):
        return self.ax.flatten()

    def features(
            self, label_x: str, label_y: str, color: str = 'black',
            add_lbl: bool = True, position: str = 'best', boxeo: tuple | None = None,
            cols_lgnd: int = 1, savefig: bool = False, ax=None
    ):
        # Use a specific axes if provided, otherwise take the first
        if ax is None:
            ax = self.ax.flat[0] if hasattr(self.ax, 'flat') else self.ax

        # Axis labels
        ax.set_xlabel(label_x, fontsize=self.fs)
        ax.set_ylabel(label_y, fontsize=self.fs)

        ax.tick_params(
            axis='both',
            labelsize=self.ft,
            length=self.lt,
            width=self.wt,
            direction='out',
        )
        ax.minorticks_on()
        ax.tick_params(
            which='minor',
            length=self.lt/2,
            width=self.wt/1.5,
            direction='out',
        )

        # Legend
        if add_lbl:
            ax.legend(loc=position, fontsize=self.fs2, ncol=cols_lgnd,
                      fancybox=True, shadow=True, bbox_to_anchor=boxeo)

        # Grid
        ax.grid(True, color=color, linestyle='-.', linewidth=0.5, alpha=0.6)

        # Show and save
        plt.show()
        if savefig:
            self.fig.savefig(self.Title + '.pdf', format='pdf')

    # def double_y_scale(self, y_label, color):

    def subplot_features(
            self, labels: list | None = None, color: str = 'black',
            add_lbl: bool = True, position: str = 'best', boxeo: tuple | None = None,
            cols_lgnd: int = 1, savefig: bool = False
    ):


        for i, axs in enumerate(self.fig.axes):
            if labels is not None:
                if labels[i][0] is not None:
                    axs.set_xlabel(labels[i][0], fontsize=self.fs)
                if labels[i][1] is not None:
                    axs.set_ylabel(labels[i][1], fontsize=self.fs)

            axs.tick_params(
                            axis='both',
                            labelsize=self.ft,
                            length=self.lt,
                            width=self.wt,
                            direction='out',
                            )
            axs.minorticks_on()
            axs.tick_params(
                            which='minor',
                            length=self.lt/2,
                            width=self.wt/1.5,
                            direction='out',
                            )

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
                              transform=self.ax[i,j].transAxes, fontsize=self.fs/1.5,
                          **text_kwargs)

if __name__ == '__main__':

    x = np.linspace(0, 1, 100)

    # pc = PlotConfig()
    # pc.ax[0,0].plot(x,y, label=r'$x^2$')
    # pc.features('x', 'y')


    pc = PlotConfig(ncols=5, nrows=5, sharex=False, sharey=False, factor_x_dist=0.2, factor_y_dist=0.2)

    for i, ax in enumerate(pc.axes):
        ax.plot(x, x**(i+1), label='')
        ax.set_ylabel('y', fontsize=pc.fs)
        ax.set_xlabel('x', fontsize=pc.fs)

    pc.subplot_features(labels=None)
