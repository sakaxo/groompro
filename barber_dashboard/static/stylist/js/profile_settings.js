function updateSocialMedia() {
  const form = $("#socialMediaHandleForm");
  let formBtn = form.find("button[type='submit']");
  const savingLoader = `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Saving...`;

  form.on("submit", function (e) {
    e.preventDefault();
    formBtn.attr("disabled", true).html(savingLoader);

    // Bootstrap validation
    if (!form[0].checkValidity()) {
      form.addClass("was-validated");
      formBtn.attr("disabled", false).html("Save");
      return;
    }

    const url = form.attr("action");
    const method = form.attr("method");
    const data = form.serialize();

    $.ajax({
      type: method,
      url: url,
      data: data,

      success: function (response) {
        formBtn.attr("disabled", false).html("Save");
        if (response.success) {
          showNotification(response.message, response.success);
        } else {
          showNotification(response.message, response.success);
        }
      },

      error: function (error) {
        console.error(error);
        const err =
          error.responseJSON.message || "An error occurred. Please try again.";
        formBtn.attr("disabled", false).html("Save");
        showNotification(err, false);
      },
    });
  });
}

function updatePersonalDetails() {
  const form = $("#form");
  let formBtn = form.find("button[type='submit']");
  const savingLoader = `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Saving...`;

  form.on("submit", function (e) {
    e.preventDefault();
    formBtn.attr("disabled", true).html(savingLoader);

    // Bootstrap validation
    if (!form[0].checkValidity()) {
      form.addClass("was-validated");
      formBtn.attr("disabled", false).html("Save");
      return;
    }

    const url = form.attr("action");
    const method = form.attr("method");
    const data = form.serialize();

    $.ajax({
      type: method,
      url: url,
      data: data,

      success: function (response) {
        formBtn.attr("disabled", false).html("Save");
        if (response.success) {
          showNotification(response.message, response.success);
        } else {
          showNotification(response.message, response.success);
        }
      },

      error: function (error) {
        console.error(error);
        const err =
          error.responseJSON.message || "An error occurred. Please try again.";
        formBtn.attr("disabled", false).html("Save");
        showNotification(err, false);
      },
    });
  });
}

// document ready
$(function () {
  // update social media
  updateSocialMedia();

  // update personal details
  updatePersonalDetails();
});
