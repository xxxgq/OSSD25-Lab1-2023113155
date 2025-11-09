# app_main.py
import gradio as gr
from video_analyzer import create_video_analyzer
from model_inference import model_inference
from ui_utils import UIUtils
from video_summarizer import generate_video_summary
from video_timeline_map import generate_video_timeline_map  # 新增导入

# 初始化智能视频分析器
video_analyzer = create_video_analyzer(model_inference.model, model_inference.processor)

def analyze_video_scenes(video_path, merge_similar):
    """
    分析视频场景
    """
    if not video_path:
        return [], "请先上传视频文件", ""
    
    try:
        # 分析视频场景
        chapters = video_analyzer.analyze_video_scenes(video_path, merge_similar)
        
        if not chapters:
            return [], "视频分析失败或没有检测到场景变化", ""
        
        # 格式化场景信息用于显示
        formatted_chapters = UIUtils.format_scene_chapters(chapters)
        
        # 生成场景总结
        summary = video_analyzer.generate_scene_summary(chapters)
        
        status_msg = f"分析完成！共检测到 {len(chapters)} 个场景"
        return formatted_chapters, status_msg, summary
        
    except Exception as e:
        return [], f"分析过程中出现错误: {str(e)}", ""

def main():
    """主函数"""
    # 创建界面并绑定事件
    demo = UIUtils.create_interface_components(
        process_input_fn=model_inference.process_input,
        generate_audio_fn=model_inference.generate_audio,
        analyze_video_scenes_fn=analyze_video_scenes,
        generate_video_summary_fn=generate_video_summary,
        generate_video_timeline_map_fn=generate_video_timeline_map  # 新增参数
    )
    
    # 启动应用
    demo.launch(
        server_name="0.0.0.0",
        server_port=7861,
        share=False,
        enable_queue=True
    )

if __name__ == "__main__":
    main()print('Hello Git')
