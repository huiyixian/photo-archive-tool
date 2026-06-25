import gradio as gr
import os
from exif_sort import run_exif_sort, write_log
from face_cluster import run_face_cluster

def run_all_process(folder_path):
    # 清空旧日志
    if os.path.exists("log.txt"):
        os.remove("log.txt")
    try:
        write_log("【1/2 开始执行EXIF时间分类】")
        run_exif_sort(folder_path)
        write_log("【2/2 开始执行人脸聚类】")
        run_face_cluster(folder_path)
        write_log("✅ 全部照片归档流程执行完毕！")
        with open("log.txt", "r", encoding="utf-8") as f:
            full_log = f.read()
        return full_log
    except Exception as err:
        err_msg = f"❌ 运行异常：{str(err)}"
        write_log(err_msg)
        with open("log.txt", "r", encoding="utf-8") as f:
            full_log = f.read()
        return full_log

# 网页界面
demo = gr.Blocks(title="照片智能归档工具")
with demo:
    gr.Markdown("# 📷 照片智能归档工具（EXIF时间分类 + 人脸聚类）")
    gr.Markdown("使用说明：输入本地照片文件夹完整路径，一键自动按拍摄年月、人脸分组归档")
    path_input = gr.Textbox(label="照片文件夹完整路径", placeholder="Mac示例：/Users/xxx/Desktop/测试照片")
    run_btn = gr.Button("一键启动完整归档", variant="primary")
    log_output = gr.Textbox(label="实时运行日志", lines=18)
    run_btn.click(fn=run_all_process, inputs=[path_input], outputs=[log_output])

if __name__ == "__main__":
    demo.queue()
    demo.launch(server_name="0.0.0.0")