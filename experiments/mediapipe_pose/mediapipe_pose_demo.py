#!/usr/bin/env python3
"""MediaPipe Pose Landmarker demo.

Install:
    python -m pip install mediapipe opencv-python numpy

Examples:
    # Image input: writes an annotated image and a JSON result.
    python experiments/mediapipe_pose/mediapipe_pose_demo.py \
        --input /path/to/person.jpg \
        --output /tmp/person_pose.jpg \
        --json-output /tmp/person_pose.json

    # Video input: writes an annotated video and JSONL frame results.
    python experiments/mediapipe_pose/mediapipe_pose_demo.py \
        --input /path/to/input.mp4 \
        --output /tmp/input_pose.mp4 \
        --json-output /tmp/input_pose.jsonl

    # Webcam input: press q to quit.
    python experiments/mediapipe_pose/mediapipe_pose_demo.py --camera 0 --show
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.request
from pathlib import Path
from typing import Any, Iterable

cv2 = None
mp = None
landmark_pb2 = None


MODEL_URLS = {
    "lite": "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/latest/pose_landmarker_lite.task",
    "full": "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/latest/pose_landmarker_full.task",
    "heavy": "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_heavy/float16/latest/pose_landmarker_heavy.task",
}

IMAGE_SUFFIXES = {".bmp", ".jpg", ".jpeg", ".png", ".webp"}

POSE_LANDMARK_NAMES = [
    "nose",
    "left_eye_inner",
    "left_eye",
    "left_eye_outer",
    "right_eye_inner",
    "right_eye",
    "right_eye_outer",
    "left_ear",
    "right_ear",
    "mouth_left",
    "mouth_right",
    "left_shoulder",
    "right_shoulder",
    "left_elbow",
    "right_elbow",
    "left_wrist",
    "right_wrist",
    "left_pinky",
    "right_pinky",
    "left_index",
    "right_index",
    "left_thumb",
    "right_thumb",
    "left_hip",
    "right_hip",
    "left_knee",
    "right_knee",
    "left_ankle",
    "right_ankle",
    "left_heel",
    "right_heel",
    "left_foot_index",
    "right_foot_index",
]


def load_dependencies() -> None:
    global cv2, landmark_pb2, mp

    try:
        import cv2 as cv2_module
        import mediapipe as mp_module
        from mediapipe.framework.formats import landmark_pb2 as landmark_pb2_module
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "Missing dependency: "
            f"{exc.name}. Install with: python -m pip install mediapipe opencv-python numpy"
        ) from exc

    cv2 = cv2_module
    mp = mp_module
    landmark_pb2 = landmark_pb2_module


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract 33 MediaPipe human pose landmarks from image, video, or webcam."
    )
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("--input", help="Path to an image or video file.")
    input_group.add_argument("--camera", type=int, help="Camera index, for example 0.")
    parser.add_argument("--output", help="Annotated image/video output path.")
    parser.add_argument(
        "--json-output",
        help="JSON output for image input, JSONL output for video/camera input.",
    )
    parser.add_argument("--model", help="Path to a local .task model file.")
    parser.add_argument(
        "--model-variant",
        choices=sorted(MODEL_URLS),
        default="lite",
        help="Auto-download model variant when --model is not provided.",
    )
    parser.add_argument("--num-poses", type=int, default=1)
    parser.add_argument("--min-detection-confidence", type=float, default=0.5)
    parser.add_argument("--min-presence-confidence", type=float, default=0.5)
    parser.add_argument("--min-tracking-confidence", type=float, default=0.5)
    parser.add_argument("--show", action="store_true", help="Display annotated frames.")
    parser.add_argument("--max-frames", type=int, default=0, help="0 means no limit.")
    return parser.parse_args()


def default_model_path(variant: str) -> Path:
    return Path(__file__).resolve().parent / "models" / f"pose_landmarker_{variant}.task"


def ensure_model(model_path: str | None, variant: str) -> Path:
    path = Path(model_path).expanduser().resolve() if model_path else default_model_path(variant)
    if path.exists():
        return path

    if model_path:
        raise FileNotFoundError(f"Model file does not exist: {path}")

    path.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading MediaPipe pose model to {path}")
    urllib.request.urlretrieve(MODEL_URLS[variant], path)
    return path


def create_landmarker(
    model_path: Path,
    running_mode: Any,
    args: argparse.Namespace,
) -> Any:
    base_options = mp.tasks.BaseOptions(model_asset_path=str(model_path))
    options = mp.tasks.vision.PoseLandmarkerOptions(
        base_options=base_options,
        running_mode=running_mode,
        num_poses=args.num_poses,
        min_pose_detection_confidence=args.min_detection_confidence,
        min_pose_presence_confidence=args.min_presence_confidence,
        min_tracking_confidence=args.min_tracking_confidence,
    )
    return mp.tasks.vision.PoseLandmarker.create_from_options(options)


def bgr_to_mp_image(frame_bgr: np.ndarray) -> mp.Image:
    frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
    return mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)


def draw_pose_landmarks(frame_bgr: np.ndarray, result: Any) -> np.ndarray:
    annotated = frame_bgr.copy()
    for pose_landmarks in result.pose_landmarks:
        landmark_list = landmark_pb2.NormalizedLandmarkList()
        landmark_list.landmark.extend(
            landmark_pb2.NormalizedLandmark(
                x=landmark.x,
                y=landmark.y,
                z=landmark.z,
                visibility=getattr(landmark, "visibility", 0.0),
            )
            for landmark in pose_landmarks
        )
        mp.solutions.drawing_utils.draw_landmarks(
            annotated,
            landmark_list,
            mp.solutions.pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp.solutions.drawing_styles.get_default_pose_landmarks_style(),
        )
    return annotated


def landmark_to_dict(
    landmark: Any,
    index: int,
    image_width: int,
    image_height: int,
    world_landmark: Any | None = None,
) -> dict[str, Any]:
    data: dict[str, Any] = {
        "index": index,
        "name": POSE_LANDMARK_NAMES[index],
        "x": landmark.x,
        "y": landmark.y,
        "z": landmark.z,
        "visibility": getattr(landmark, "visibility", None),
        "presence": getattr(landmark, "presence", None),
        "pixel_x": landmark.x * image_width,
        "pixel_y": landmark.y * image_height,
    }
    if world_landmark is not None:
        data["world"] = {
            "x": world_landmark.x,
            "y": world_landmark.y,
            "z": world_landmark.z,
            "visibility": getattr(world_landmark, "visibility", None),
            "presence": getattr(world_landmark, "presence", None),
        }
    return data


def result_to_dict(
    result: Any,
    image_width: int,
    image_height: int,
    frame_index: int | None = None,
    timestamp_ms: int | None = None,
) -> dict[str, Any]:
    poses: list[dict[str, Any]] = []
    for pose_index, pose_landmarks in enumerate(result.pose_landmarks):
        world_landmarks = (
            result.pose_world_landmarks[pose_index]
            if pose_index < len(result.pose_world_landmarks)
            else None
        )
        poses.append(
            {
                "pose_index": pose_index,
                "landmarks": [
                    landmark_to_dict(
                        landmark,
                        index,
                        image_width,
                        image_height,
                        world_landmarks[index] if world_landmarks else None,
                    )
                    for index, landmark in enumerate(pose_landmarks)
                ],
            }
        )
    return {
        "frame_index": frame_index,
        "timestamp_ms": timestamp_ms,
        "image_width": image_width,
        "image_height": image_height,
        "num_poses": len(poses),
        "poses": poses,
    }


def write_json(path: str | None, payload: dict[str, Any]) -> None:
    if not path:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def append_jsonl(path: str | None, payloads: Iterable[dict[str, Any]]) -> None:
    if not path:
        frame_count = 0
        for _ in payloads:
            frame_count += 1
        print(f"Processed {frame_count} frames.")
        return
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    frame_count = 0
    with output_path.open("w", encoding="utf-8") as f:
        for payload in payloads:
            f.write(json.dumps(payload, ensure_ascii=False) + "\n")
            frame_count += 1
    print(f"Processed {frame_count} frames. Wrote landmarks to {output_path}")


def process_image(input_path: Path, model_path: Path, args: argparse.Namespace) -> None:
    frame = cv2.imread(str(input_path))
    if frame is None:
        raise ValueError(f"Failed to read image: {input_path}")

    height, width = frame.shape[:2]
    with create_landmarker(model_path, mp.tasks.vision.RunningMode.IMAGE, args) as landmarker:
        result = landmarker.detect(bgr_to_mp_image(frame))

    annotated = draw_pose_landmarks(frame, result)
    payload = result_to_dict(result, width, height)

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(output_path), annotated)
    if args.show:
        cv2.imshow("MediaPipe Pose", annotated)
        cv2.waitKey(0)
    write_json(args.json_output, payload)


def open_video_writer(
    output_path: str | None,
    width: int,
    height: int,
    fps: float,
) -> cv2.VideoWriter | None:
    if not output_path:
        return None
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(path), fourcc, fps if fps > 0 else 25.0, (width, height))
    if not writer.isOpened():
        raise RuntimeError(f"Failed to open video writer: {path}")
    return writer


def iter_video_results(
    capture: cv2.VideoCapture,
    landmarker: Any,
    args: argparse.Namespace,
    writer: cv2.VideoWriter | None,
    use_camera_clock: bool,
) -> Iterable[dict[str, Any]]:
    fps = capture.get(cv2.CAP_PROP_FPS)
    start_time = time.monotonic()
    frame_index = 0

    while capture.isOpened():
        ok, frame = capture.read()
        if not ok:
            break

        height, width = frame.shape[:2]
        if use_camera_clock:
            timestamp_ms = int((time.monotonic() - start_time) * 1000)
        else:
            timestamp_ms = int(frame_index * 1000 / fps) if fps > 0 else frame_index * 40

        result = landmarker.detect_for_video(bgr_to_mp_image(frame), timestamp_ms)
        annotated = draw_pose_landmarks(frame, result)

        if writer is not None:
            writer.write(annotated)
        if args.show:
            cv2.imshow("MediaPipe Pose", annotated)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        yield result_to_dict(result, width, height, frame_index, timestamp_ms)

        frame_index += 1
        if args.max_frames and frame_index >= args.max_frames:
            break


def process_video_or_camera(model_path: Path, args: argparse.Namespace) -> None:
    source: str | int = args.camera if args.camera is not None else str(Path(args.input))
    capture = cv2.VideoCapture(source)
    if not capture.isOpened():
        raise RuntimeError(f"Failed to open video source: {source}")

    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = capture.get(cv2.CAP_PROP_FPS)
    writer = open_video_writer(args.output, width, height, fps)

    with create_landmarker(model_path, mp.tasks.vision.RunningMode.VIDEO, args) as landmarker:
        try:
            append_jsonl(
                args.json_output,
                iter_video_results(
                    capture,
                    landmarker,
                    args,
                    writer,
                    use_camera_clock=args.camera is not None,
                ),
            )
        finally:
            capture.release()
            if writer is not None:
                writer.release()
            if args.show:
                cv2.destroyAllWindows()


def main() -> None:
    args = parse_args()
    load_dependencies()
    model_path = ensure_model(args.model, args.model_variant)

    if args.input and Path(args.input).suffix.lower() in IMAGE_SUFFIXES:
        process_image(Path(args.input), model_path, args)
    else:
        process_video_or_camera(model_path, args)


if __name__ == "__main__":
    main()
