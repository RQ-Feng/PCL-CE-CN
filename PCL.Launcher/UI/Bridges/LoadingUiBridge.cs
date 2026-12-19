using Avalonia.Threading;
using PCL.UI.SystemIntegration;
using PCL.Views.Pages.Speed;
using PCL.Views.Shell;

namespace PCL.UI.Bridges;

/// <summary>加载框架通知：下载按钮、任务栏进度与任务管理页事件。</summary>
public sealed class LoadingUiBridge : ILoadingUi
{
    public void TaskAdded(Loading.LoaderBase loader)
    {
        NotifyTaskPage(_ => PageSpeedLeft.OnTaskAdded(loader));
        RefreshDownloadButtonDelayed();
    }

    public void TaskRemoved(Loading.LoaderBase loader)
    {
        NotifyTaskPage(_ => PageSpeedLeft.OnTaskRemoved(loader));
        RefreshDownloadButtonDelayed();
    }

    public void TaskRefreshed(Loading.LoaderBase loader)
    {
        NotifyTaskPage(_ => PageSpeedLeft.OnTaskRefreshed(loader));
        RefreshDownloadButtonDelayed();
    }

    public void RefreshDownloadButton()
    {
        ExtraButtonsPanel.Current?.RefreshDownloadButton();
    }

    public void UpdateButtonProgress(double progress)
    {
        ExtraButtonsPanel.Current?.UpdateButtonProgress(progress);
    }

    public void UpdateTaskbar(TaskbarProgressState state, double progress)
    {
        TaskbarProgress.Update(state, progress);
    }

    /// <summary>任务列表事件在业务线程触发，统一投递到 UI 线程，确保页面读到最新的任务栏列表。</summary>
    private static void NotifyTaskPage(Action<PageSpeedLeft> action)
    {
        var host = PageSpeedLeft.Current;
        // 任务管理页按需创建；未打开时无需刷新，进入页面后会从 loaderTaskbar 同步当前任务。
        if (host is null) return;
        Dispatcher.UIThread.Post(() => action(host));
    }

    private static void RefreshDownloadButtonDelayed()
    {
        Dispatcher.UIThread.Post(() => { ExtraButtonsPanel.Current?.RefreshDownloadButton(); });
    }
}