def test_comparison_question():
    q = "How did Apple revenue change after COVID?"
    result = run_prompt(q)

    assert result["company"] == "Apple"
    assert result["comparison_required"] is True
