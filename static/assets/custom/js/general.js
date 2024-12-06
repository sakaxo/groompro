/**
 * Displays a notification message on the screen.
 *
 * @param {string} message - The message to display in the notification.
 * @param {boolean} [isSuccess=false] - Determines the type of notification. If true, a success notification is shown; otherwise, an error notification is shown.
 * @param {number} [delay=5000] - The duration (in milliseconds) for which the notification is displayed before it fades out.
 */
function showNotification(message = "", isSuccess = false, delay = 5000) {
  // Create the notification div dynamically
  var notificationElement = $("<div></div>")
    .addClass("alert position-fixed")
    .css({
      bottom: "20px",
      right: "20px",
      zIndex: 1050,
      display: "none",
    });

  if (isSuccess) {
    notificationElement.addClass("alert-success");
  } else {
    notificationElement.addClass("alert-danger");
  }

  // Set the message for the notification
  notificationElement.text(message);

  // Append the notification to the body
  $("body").append(notificationElement);

  // Show the notification with a fade effect
  notificationElement.fadeIn();

  // Hide the notification after delay milliseconds
  setTimeout(function () {
    notificationElement.fadeOut(function () {
      notificationElement.remove(); // Remove the element after hiding
    });
  }, delay);
}

function configureDeleteModal(recordType, recordId, deleteUrl) {
  // Set the title and body text dynamically for the delete modal
  $("#deleteRecordModal #modalTitle").text(
    `Are you sure you want to delete this ${recordType}?`
  );
  $("#deleteRecordModal #modalBody").text(
    `Deleting this ${recordType} will remove it permanently from the system.`
  );

  // Set the hidden input with the record ID
  $("#deleteRecordModal #deleteRecordId").val(recordId);

  // Set the form action URL
  $("#deleteRecordModal #deleteForm").attr("action", deleteUrl);

  // Show the delete modal
  $("#deleteRecordModal").modal("show");
}

// function deleteRecord(callback) {
//   var btn = $("#deleteRecordModal #deleteRecordBtn");
//   var deleting = `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Deleting...`;

//   // Disable the delete button
//   btn.prop("disabled", true);
//   btn.html(deleting);

//   var formData = $("#deleteForm").serialize();

//   const deleteUrl = $("#deleteForm").attr("action");

//   // Send an AJAX request to delete the record
//   $.ajax({
//     url: deleteUrl,
//     type: "POST",
//     data: formData,

//     success: function (response) {
//       btn.prop("disabled", false);
//       btn.text("Yes, Delete it");

//       if (response.success) {
//         callback();
//         showNotification(response.message, true);
//         $("#deleteRecordModal").modal("hide");
//       } else {
//         showNotification(response.message, false);
//       }
//     },

//     error: function (error) {
//       btn.prop("disabled", false);
//       btn.text("Yes, Delete it");

//       const errorMessage = error.responseJSON.message || "An error occurred";

//       showNotification(errorMessage, false);
//     },
//   });
// }

function deleteRecord(callbacks) {
  if (!Array.isArray(callbacks)) {
    callbacks = [callbacks]; // Wrap a single callback in an array
  }

  var btn = $("#deleteRecordModal #deleteRecordBtn");
  var deleting = `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Deleting...`;

  // Disable the delete button
  btn.prop("disabled", true);
  btn.html(deleting);

  var formData = $("#deleteForm").serialize();
  const deleteUrl = $("#deleteForm").attr("action");

  // Send an AJAX request to delete the record
  $.ajax({
    url: deleteUrl,
    type: "POST",
    data: formData,

    success: function (response) {
      btn.prop("disabled", false);
      btn.text("Yes, Delete it");

      if (response.success) {
        // Execute all callbacks
        callbacks.forEach((callback) => {
          if (typeof callback === "function") {
            callback();
          }
        });

        showNotification(response.message, true);
        $("#deleteRecordModal").modal("hide");
      } else {
        showNotification(response.message, false);
      }
    },

    error: function (error) {
      btn.prop("disabled", false);
      btn.text("Yes, Delete it");

      const errorMessage = error.responseJSON?.message || "An error occurred";
      showNotification(errorMessage, false);
    },
  });
}
