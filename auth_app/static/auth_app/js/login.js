function validateLoginForm() {
  isValid = true;
  if ($("#email").val() == "") {
    $("#email").addClass("border-danger");
    $("#email").next().text("Email is required.");
    isValid = false;
  } else {
    $("#email").removeClass("border-danger");
    $("#email").next().text("");
  }

  //   email check
  var email = $("#email").val();
  var emailReg = /^([\w-\.]+@([\w-]+\.)+[\w-]{2,4})?$/;
  if (!emailReg.test(email)) {
    $("#email").addClass("border-danger");
    $("#email").next().text("Please enter a valid email.");
    isValid = false;
  } else {
    $("#email").removeClass("border-danger");
    $("#email").next().text("");
  }

  if ($("#password-input").val() == "") {
    $("#password-input").addClass("border-danger");
    $("#passwordError").text("Password is required.");
    isValid = false;
  } else {
    $("#password-input").removeClass("border-danger");
    $("#passwordError").text("");
  }
  return isValid;
}

function addRealTimeFormValidation() {
  $("#email").keyup(function () {
    if ($(this).val() == "") {
      $(this).addClass("border-danger");
      $(this).next().text("Email is required.");
    } else {
      $(this).removeClass("border-danger");
      $(this).next().text("");
    }
  });

  //   email check

  $("#email").keyup(function () {
    var email = $(this).val();
    var emailReg = /^([\w-\.]+@([\w-]+\.)+[\w-]{2,4})?$/;
    if (!emailReg.test(email)) {
      $(this).addClass("border-danger");
      $(this).next().text("Please enter a valid email.");
    } else {
      $(this).removeClass("border-danger");
      $(this).next().text("");
    }
  });

  $("#password-input").keyup(function () {
    if ($(this).val() == "") {
      $(this).addClass("border-danger");
      $("#passwordError").text("Password is required.");
    } else {
      $(this).removeClass("border-danger");
      $("#passwordError").text("");
    }
  });
}

$(document).ready(function () {
  addRealTimeFormValidation();

  // Submit form
  $("#loginForm").submit(function (event) {
    event.preventDefault();

    var loginBtn = $("#loginBtn");

    // Reset the error alert before submission
    $("#errorAlert").addClass("d-none");
    $("#errorAlertText").text("");

    loginBtn
      .prop("disabled", true)
      .html(
        '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Loading...'
      );

    // Validate form
    if (!validateLoginForm()) {
      loginBtn.prop("disabled", false).html("Sign In");
      return;
    }

    // Get form data and send an AJAX POST request
    var formData = $(this).serialize();
    var url = $(this).attr("action");

    $.ajax({
      url: url,
      type: "POST",
      data: formData,
      success: function (response) {
        if (response.success) {
          // Redirect to the specified URL
          window.location.href = response.redirect_url;
        } else {
          // Always re-show the alert even if it was manually dismissed
          $("#errorAlertText").text(response.message);
          $("#errorAlert").removeClass("d-none").hide().fadeIn(); // Ensures it re-triggers
          loginBtn.prop("disabled", false).html("Sign In");
        }
      },
      error: function (xhr, status, error) {
        console.error(xhr.responseText);
        alert("An error occurred. Please try again later.");
        loginBtn.prop("disabled", false).html("Sign In");
      },
    });
  });
});
