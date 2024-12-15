/**
 * staff_users.js
 *
 * This script provides functionalities to manage staff user data within a web-based admin application.
 * The key features include:
 * - Fetching and displaying user data from the server.
 * - Adding or updating user details through a modal form.
 * - Handling user search functionality.
 * - Enabling user deletion with confirmation.
 *
 * Dependencies:
 * - jQuery
 * - Bootstrap (for modal and spinner components)
 *
 * Functions:
 * - fetchUsers
 * - createUpdateUser
 * - prepareUserModal
 * - Event Handlers (jQuery Document Ready)
 *
 */

/**
 * fetchUsers(search = "")
 *
 * Fetches a list of users from the server and dynamically updates the user table.
 * Displays a loading spinner while fetching data and handles empty search results gracefully.
 *
 * Parameters:
 * - search (string): Optional search query to filter users.
 *
 * AJAX Request:
 * - URL: "/admin-app/get-users/"
 * - Method: GET
 * - Data: { search: string }
 *
 * Success Response:
 * - Updates the user table with retrieved user data.
 * - Displays a message if no users are found.
 *
 * Error Handling:
 * - Logs errors to the console.
 * - Displays an alert for failed requests.
 */
function fetchUsers(search = "") {
  const userTableBody = $("#userTableBody");

  userTableBody.html(`
      <tr>
        <td colspan="6" class="text-center">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </td>
      </tr>
    `); // Show loading spinner

  $.ajax({
    url: "/admin-app/get-users/",
    type: "GET",
    data: {
      search: search,
    },

    success: function (response) {
      const users = response.users;
      userTableBody.empty(); // Clear any existing rows

      if (users.length === 0) {
        userTableBody.append(`
            <tr>
              <td colspan="6" class="text-center">No users found.</td>
            </tr>
          `);
        return;
      }

      // Append user rows dynamically
      users.forEach((user, index) => {
        userTableBody.append(`
            <tr>
              <td>${index + 1}</td>
              <td>${user.first_name} ${user.last_name}</td>
              <td>${user.email}</td>
              <td>${user.phone_number}</td>
              <td>${user.gender || "Not specified"}</td>
              <td>
                <a
                  href="javascript:void(0);"
                  class="trigger-edit-user-modal btn btn-sm btn-primary"
                  data-user-id="${user.id}"
                  data-user-email="${user.email}"
                  data-user-first-name="${user.first_name}"
                  data-user-last-name="${user.last_name}"
                  data-user-phone-number="${user.phone_number}"
                  data-user-gender="${user.gender || ""}"
                >
                  Edit
                </a>
                 <button class="btn btn-sm btn-danger"  onclick="configureDeleteModal('User', '${
                   user.id
                 }', '/admin-app/user/delete/')">
                Delete
                </button>
              </td>
            </tr>
          `);
      });
    },
    error: function (error) {
      // put error on table
      userTableBody.empty().html(`
          <tr>
            <td colspan="6" class="text-center text-danger">Failed to fetch users.</td>
          </tr>
        `);
      console.error("AJAX error:", error); // Log error
    },
  });
}

/**
 * createUpdateUser()
 *
 * Handles the form submission for creating or updating a user.
 * Includes validation, error feedback, and dynamic visual indicators during AJAX requests.
 *
 * Workflow:
 * 1. Validates the form and prevents submission if invalid.
 * 2. Sends form data via an AJAX POST request.
 * 3. Provides real-time feedback, including a spinner during submission.
 * 4. Updates the user list on successful response or shows validation errors.
 *
 * AJAX Request:
 * - URL: Specified in the form's "action" attribute.
 * - Method: POST
 * - Data: Serialized form data.
 *
 * Success Response:
 * - Clears and resets the form.
 * - Hides the modal.
 * - Displays a success notification.
 * - Refreshes the user list.
 *
 * Error Handling:
 * - Highlights invalid fields and displays specific error messages.
 * - Logs errors to the console.
 */
function createUpdateUser() {
  const addEditUserForm = $("#addEditUserForm");
  const modalSubmitButton = $("#modalSubmitButton");
  const addUserModal = $("#addUserModal");

  addEditUserForm.on("submit", function (event) {
    event.preventDefault();

    // Clear previous validation styles
    addEditUserForm
      .find(".is-valid, .is-invalid")
      .removeClass("is-valid is-invalid");

    // Validate the form
    if (!this.checkValidity()) {
      event.stopPropagation();
      $(this).addClass("was-validated");
      return;
    }

    $(this).addClass("was-validated");

    // Serialize the form data
    const formData = addEditUserForm.serialize();

    // AJAX request to create or update user
    $.ajax({
      url: addEditUserForm.attr("action"),
      type: "POST",
      data: formData,

      beforeSend: function () {
        modalSubmitButton.prop("disabled", true).html(`
            <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span>
            Adding...
            `);
      },

      success: function (response) {
        console.log("AJAX response:", response); // Debug response
        if (response.success) {
          // Clear the form
          addEditUserForm[0].reset();
          addEditUserForm.removeClass("was-validated");

          // Hide the modal
          addUserModal.modal("hide");

          // Show notification
          showNotification(
            response.message || "User saved successfully!",
            true
          );

          // Refresh user list
          fetchUsers();
        } else {
          if (response.errors) {
            // addEditUserForm.addClass("was-validated");

            $.each(response.errors, function (key, value) {
              const fieldElement = $(`[name=${key}]`);
              fieldElement.removeClass("is-valid").addClass("is-invalid");

              // Show the error message in the nearest invalid-feedback element
              const feedbackElement =
                fieldElement.siblings(".invalid-feedback");
              if (feedbackElement.length) {
                feedbackElement.text(value);
              }
            });
          }
        }
      },
      error: function (error) {
        console.error("AJAX error:", error); // Log error
        // Show notification
        showNotification(
          error.responseJSON?.message || "An error occurred",
          false
        );
      },
      complete: function () {
        modalSubmitButton.prop("disabled", false).html("Add User");
      },
    });
  });
}

/**
 * prepareUserModal(user = null)
 *
 * Prepares the modal for adding or editing a user's details.
 * If user data is provided, it populates the form fields; otherwise, it resets the form for a new entry.
 *
 * Parameters:
 * - user (object | null): User data to pre-fill the form. If null, the form is reset for a new user.
 *
 * Workflow:
 * 1. Resets or populates the form fields.
 * 2. Updates modal title and submit button text based on the operation (add or edit).
 * 3. Displays the modal for user interaction.
 */
function prepareUserModal(user = null) {
  const addEditUserForm = $("#addEditUserForm");
  const modalSubmitButton = $("#modalSubmitButton");
  const modalTitle = $("#addUserModalLabel");
  const addUserModal = $("#addUserModal");

  addEditUserForm[0].reset();
  addEditUserForm.removeClass("was-validated");

  if (user) {
    $("#userId").val(user.id);
    $("#email").val(user.email);
    $("#first_name").val(user.first_name);
    $("#last_name").val(user.last_name);
    $("#phone_number").val(user.phone_number);
    $("#gender").val(user.gender || ""); // Handle empty gender
    modalSubmitButton.text("Update User");
    modalTitle.text("Edit User Information");
  } else {
    $("#userId").val("");
    modalSubmitButton.text("Add User");
    modalTitle.text("Add New User");
  }

  addUserModal.modal("show");
}

/**
 * Event Handlers (jQuery Document Ready)
 *
 * Initializes event listeners and fetches the initial user list on page load.
 *
 * Features:
 * - Handles "Add User" button clicks to open the modal for new user entry.
 * - Handles "Edit User" button clicks to populate the modal with existing user data.
 * - Triggers the user search function on live input changes in the search bar.
 * - Submits the form for creating or updating users.
 * - Manages user deletion through a confirmation modal.
 *
 * Workflow:
 * 1. Attaches click and input event listeners to relevant DOM elements.
 * 2. Fetches the initial user list.
 * 3. Updates the user table dynamically as actions are performed.
 */
$(document).ready(function () {
  $(".add-btn").on("click", function () {
    prepareUserModal();
  });

  $(document).on("click", ".trigger-edit-user-modal", function () {
    const user = {
      id: $(this).data("user-id"),
      email: $(this).data("user-email"),
      first_name: $(this).data("user-first-name"),
      last_name: $(this).data("user-last-name"),
      phone_number: $(this).data("user-phone-number"),
      gender: $(this).data("user-gender"),
    };
    prepareUserModal(user);
  });

  fetchUsers();
  // perform search
  //   perform search
  $("#searchUser").on("keyup", function () {
    fetchUsers($(this).val());
  });

  //   create or update user
  createUpdateUser();

  //   handle delete
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(fetchUsers);
  });
});
