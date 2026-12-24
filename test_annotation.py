import matplotlib.pyplot as plt

from mpldatacursor import datacursor


def test_annotation_belongs_to_figure_and_keeps_source_axes():
    fig, (ax, other) = plt.subplots(1, 2)
    try:
        label = ax.text(0, 0, 'existing label')
        cursor = datacursor(ax.plot([1, 2]))
        annotation = cursor.annotations[ax]
        assert list(ax.texts) == [label]
        assert annotation.axes is ax
        assert annotation.figure is fig
        assert fig.texts.count(annotation) == 1
        annotation.set_visible(True)
        fig.canvas.draw()
    finally:
        plt.close(fig)
