"""Declared serving metrics match each active profile's serving capacity."""

from __future__ import annotations

import llm_gpu_serving.declared_metrics_helpers as helpers
from llm_gpu_serving.declared_metrics_helpers import (
    COLLECTOR_DIR,
    LEGACY_GROUP,
    LEGACY_ROOT,
    LLAMACPP_ROOT,
    METRIC_FILE,
    SGLANG_ROOT,
    VLLM_ROOT,
    _capacity_from_flags,
    _expected,
    _guest_vars,
    _legacy_context,
    _llamacpp_context,
    _load,
    _render_publish,
    _rendered_flag,
    _vllm_context,
    group_var,
)


def test_vllm_active_profile_declares_its_slots_and_context():
    context = _vllm_context(legacy=False)
    profile = context["vllm_serving_profiles"]["flash-next-64k-8-fp8-mtp"]
    dest, content = _render_publish(VLLM_ROOT, "tasks/activate.yml", context)
    assert dest == f"{COLLECTOR_DIR}/{METRIC_FILE}"
    assert content == _expected(
        group_var("llm_gpu_accelerator"),
        "flash-next-64k-8-fp8-mtp",
        context["vllm_serving_engine"],
        profile["max_num_seqs"],
        profile["max_model_len"],
    )


def test_legacy_group_member_labels_the_vllm_lane_gpu_secondary():
    context = _vllm_context(legacy=True)
    profile = context["vllm_serving_profiles"]["flash-next-64k-8-fp8-mtp"]
    _, content = _render_publish(VLLM_ROOT, "tasks/activate.yml", context)
    assert content == _expected(
        group_var("llm_gpu_accelerator", LEGACY_GROUP),
        "flash-next-64k-8-fp8-mtp",
        context["vllm_serving_engine"],
        profile["max_num_seqs"],
        profile["max_model_len"],
    )


def test_legacy_llama_cpp_profile_declares_its_slots_and_per_slot_context():
    context = _legacy_context("small", legacy=True)
    profile = context["llm_gpu_serving_profiles"]["small"]
    dest, content = _render_publish(LEGACY_ROOT, "tasks/main.yml", context)
    assert dest == f"{COLLECTOR_DIR}/{METRIC_FILE}"
    assert content == _expected(
        group_var("llm_gpu_accelerator", LEGACY_GROUP),
        "small",
        profile["engine"],
        profile["max_num_seqs"],
        profile["max_model_len"],
    )


def test_active_and_co_resident_profiles_are_published_together():
    selected_profiles = ["small", "small-c4-64k"]
    context = _legacy_context(
        "small",
        legacy=True,
        co_resident_profiles=selected_profiles[1:],
    )
    dest, content = _render_publish(LEGACY_ROOT, "tasks/main.yml", context)
    accelerator = group_var("llm_gpu_accelerator", LEGACY_GROUP)
    expected = "".join(
        _expected(
            accelerator,
            profile_name,
            context["llm_gpu_serving_profiles"][profile_name]["engine"],
            context["llm_gpu_serving_profiles"][profile_name]["max_num_seqs"],
            context["llm_gpu_serving_profiles"][profile_name]["max_model_len"],
        )
        for profile_name in selected_profiles
    )
    assert dest == f"{COLLECTOR_DIR}/{METRIC_FILE}"
    assert content == expected


def test_non_legacy_llama_cpp_profile_labels_gpu_primary():
    context = _legacy_context("small", legacy=False)
    profile = context["llm_gpu_serving_profiles"]["small"]
    _, content = _render_publish(LEGACY_ROOT, "tasks/main.yml", context)
    assert content == _expected(
        group_var("llm_gpu_accelerator"),
        "small",
        profile["engine"],
        profile["max_num_seqs"],
        profile["max_model_len"],
    )


def test_llamacpp_serving_profile_publishes_through_the_shared_task():
    context = _llamacpp_context("small", legacy=False)
    profile = context["llamacpp_serving_profiles"]["small"]
    dest, content = _render_publish(LLAMACPP_ROOT, "tasks/activate.yml", context)
    assert dest == f"{COLLECTOR_DIR}/{METRIC_FILE}"
    assert content == _expected(
        group_var("llm_gpu_accelerator"),
        "small",
        context["llamacpp_serving_engine"],
        profile["max_num_seqs"],
        profile["max_model_len"],
    )


def test_sglang_serving_profile_publishes_through_the_shared_task():
    profiles_file = _load(SGLANG_ROOT / "defaults/main/10-profiles.yml")
    profiles = profiles_file["sglang_serving_profiles"]
    for profile_name, profile in profiles.items():
        context = {
            "sglang_serving_profiles": profiles,
            "sglang_serving_active_profile": profile_name,
            "sglang_serving_engine": profiles_file["sglang_serving_engine"],
        } | _guest_vars(legacy=False)
        dest, content = _render_publish(SGLANG_ROOT, "tasks/activate.yml", context)
        assert dest == f"{COLLECTOR_DIR}/{METRIC_FILE}"
        assert content == _expected(
            group_var("llm_gpu_accelerator"),
            profile_name,
            context["sglang_serving_engine"],
            profile["max_num_seqs"],
            profile["max_model_len"],
        )


def test_declared_metrics_match_rendered_start_flag_values():
    vllm_context = _vllm_context(legacy=False)
    vllm_profile = vllm_context["vllm_serving_profiles"]["flash-next-64k-8-fp8-mtp"]
    _, vllm_content = _render_publish(VLLM_ROOT, "tasks/activate.yml", vllm_context)
    assert vllm_content == _expected(
        group_var("llm_gpu_accelerator"),
        "flash-next-64k-8-fp8-mtp",
        vllm_context["vllm_serving_engine"],
        *_capacity_from_flags(
            VLLM_ROOT / "templates/vllm-serving.service.j2",
            {"vllm_serving_profile": vllm_profile},
            "vllm",
        ),
    )

    llamacpp_context = _llamacpp_context("small", legacy=False)
    llamacpp_profile = llamacpp_context["llamacpp_serving_profiles"]["small"]
    _, llamacpp_content = _render_publish(
        LLAMACPP_ROOT,
        "tasks/activate.yml",
        llamacpp_context,
    )
    assert llamacpp_content == _expected(
        group_var("llm_gpu_accelerator"),
        "small",
        llamacpp_context["llamacpp_serving_engine"],
        *_capacity_from_flags(
            LLAMACPP_ROOT / "templates/llama-cpp-serve-args.j2",
            {"lc_profile": llamacpp_profile},
            "llama_cpp",
        ),
    )

    legacy_context = _legacy_context(
        "small",
        legacy=True,
        co_resident_profiles=["small-c4-64k"],
    )
    selected_profiles = ["small", "small-c4-64k"]
    _, legacy_content = _render_publish(LEGACY_ROOT, "tasks/main.yml", legacy_context)
    legacy_accelerator = group_var("llm_gpu_accelerator", LEGACY_GROUP)
    legacy_expected = "".join(
        _expected(
            legacy_accelerator,
            profile_name,
            legacy_context["llm_gpu_serving_profiles"][profile_name]["engine"],
            *_capacity_from_flags(
                LEGACY_ROOT / "templates/llama-cpp-serve-args.j2",
                {"lc_profile": legacy_context["llm_gpu_serving_profiles"][profile_name]},
                "llama_cpp",
            ),
        )
        for profile_name in selected_profiles
    )
    assert legacy_content == legacy_expected

    # The legacy group's selectable profiles are llama_cpp now. The primary
    # profile's per-slot context is max_model_len; its --ctx-size renders the
    # unified kv_total_tokens pool instead, so the flag oracle below pins the
    # pool while the declared metric pins the per-slot limit.
    gpu_primary_context = _legacy_context("qwen4-35b-a3b-ud-q6-k-xl", legacy=True)
    gpu_primary_profile = gpu_primary_context["llm_gpu_serving_profiles"]["qwen4-35b-a3b-ud-q6-k-xl"]
    _, gpu_primary_content = _render_publish(LEGACY_ROOT, "tasks/main.yml", gpu_primary_context)
    assert gpu_primary_content == _expected(
        legacy_accelerator,
        "qwen4-35b-a3b-ud-q6-k-xl",
        gpu_primary_profile["engine"],
        gpu_primary_profile["max_num_seqs"],
        gpu_primary_profile["max_model_len"],
    )
    assert _rendered_flag(
        LEGACY_ROOT / "templates/llama-cpp-serve-args.j2",
        {"lc_profile": gpu_primary_profile},
        "--ctx-size",
    ) == gpu_primary_profile["kv_total_tokens"]


def test_a_profile_with_a_declared_maximum_publishes_it_and_others_do_not() -> None:
    copy = helpers._module_task(helpers.SHARED_ROOT / "tasks/publish.yml", "ansible.builtin.copy")
    context = {
        **helpers.DEFAULTS,
        "llm_gpu_accelerator": "lane-a",
        "llm_serving_declared_metrics_engine": "vllm",
        "llm_serving_declared_metrics_profile_names": ["with", "without"],
        "llm_serving_declared_metrics_profiles": {
            "with": {"max_num_seqs": 2, "max_model_len": 8, "max_generation_tokens_per_second": 1000},
            "without": {"max_num_seqs": 3, "max_model_len": 9},
        },
    }
    content = helpers._text(copy["ansible.builtin.copy"]["content"], context)
    assert content == (
        helpers._expected("lane-a", "with", "vllm", 2, 8, max_rate=1000)
        + helpers._expected("lane-a", "without", "vllm", 3, 9)
    )
