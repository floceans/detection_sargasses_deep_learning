import torch
import torch.nn as nn
from collections import OrderedDict
from typing import Tuple


class MyModel(nn.Module):
    """
    Returns a u_net architecture, with uninitialised weights, matching desired numbers of input and output channels.

    Implementation from the original paper: https://arxiv.org/pdf/1505.04597.pdf.
    """

    def __init__(
        self,
        in_channels,
        out_channels,
        input_shape: Tuple[int, int],
    ):
        super().__init__()

        # TODO: implement your own segmentation model

        self.in_channels = in_channels
        self.out_channels = out_channels
        self.input_shape = input_shape

        # ...

    def forward(self, x):
        # ...

        return output
