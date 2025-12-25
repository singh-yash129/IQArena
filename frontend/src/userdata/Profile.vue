<template>
<form @submit.prevent="createProfile('PersonalImage')">
  <div id="card">
    <h4 style="margin-bottom: -14px">Profile Picture</h4>

    <div
      style="
        display: flex;
        align-items: center;
        flex-wrap: nowrap;
        justify-content: space-around;
        margin-top: 0px;
      "
    >
      <div id="profile_img" style="display: flex; align-items: center; gap: 30px">
        <!-- Default View -->
        <div v-if="!editingPersonalImage">
          <img
            :src="Image.subject_image || require('@/assets/default.jpg')"
            alt="Profile"
            id="default_img"
            style="
              width: 250px;
              height: 250px;
              border-radius: 50%;
              object-fit: fill;
              padding: 10px;
              border: 1px solid salmon;
              cursor: pointer;
            "
          />
          <button
            type="button"
            style="
              margin-top: 10px;
              background: yellowgreen;
              display: flex;
              align-items: center;
              gap: 5px;
              float: right;
            "
            @click="editingPersonalImage = true"
          >
            <i class="fa-solid fa-edit"></i> Edit
          </button>
        </div>

        <!-- Editing View -->
        <div v-else style="display: flex; align-items: center; gap: 30px">
          <img
            :src="preview || Image.subject_image || require('@/assets/default.jpg')"
            alt="Preview Profile"
            id="preview_img"
            style="
              width: 250px;
              height: 250px;
              border-radius: 50%;
              object-fit: fill;
              padding: 10px;
              border: 1px solid salmon;
              cursor: pointer;
            "
          />

          <div style="display: flex; flex-direction: column; gap: 10px">
            <i
              class="fa-solid fa-edit"
              style="
                color: purple;
                padding: 10px;
                background-color: #fff;
                border-radius: 50%;
                box-shadow: 0px 0px 1px 1px;
                cursor: pointer;
              "
              @click="select_img"
              title="Change Image"
            ></i>

            <i
              v-if="preview || Image.subject_image"
              class="fa-solid fa-trash"
              style="
                color: red;
                padding: 10px;
                background-color: #fff;
                border-radius: 50%;
                box-shadow: 0px 0px 1px 1px;
                cursor: pointer;
              "
              @click="clear_img"
              title="Remove Image"
            ></i>

            <i
              class="fa-solid fa-save"
              style="
                color: green;
                padding: 10px;
                background-color: #fff;
                border-radius: 50%;
                box-shadow: 0px 0px 1px 1px;
                cursor: pointer;
              "
              @click="saveProfileImage"
              title="Save"
            ></i>

            <i
              class="fa-solid fa-xmark"
              style="
                color: #555;
                padding: 10px;
                background-color: #fff;
                border-radius: 50%;
                box-shadow: 0px 0px 1px 1px;
                cursor: pointer;
              "
              @click="cancelProfileImage"
              title="Cancel"
            ></i>
          </div>

          <!-- Hidden File Input -->
          <input
            type="file"
            ref="personalImg"
            id="personal_img"
            @change="preview_img"
            style="display: none"
          />
        </div>
      </div>

      <!-- Avatar Gallery -->
      <div id="avatar" v-if="editingPersonalImage">
        <div
          class="cards"
          v-for="(avatar, index) in avatars"
          :key="index"
          @click="preview_avatar(avatar)"
        >
          <img :src="avatar" :alt="`Avatar ${index + 1}`" />
        </div>
      </div>
    </div>
  </div>
</form>

  <form @submit.prevent="createProfile('PersonalData')">
    <div id="card" class="personalDetails">
      <h4>Personal Details</h4>
      <div style="
          display: flex;
          align-items: center;
          justify-content: space-around;
        ">
        <div id="row">
          <label for="first_name">First Name <span style="color: red">*</span></label>
          <input type="text" id="first_name" name="first_name" placeholder="First Name" v-model="personal.firstname"
            :disabled="!editingPersonalData" />
        </div>
        <div id="row">
          <label for="last_name">Last Name <span style="color: red">*</span></label>
          <input type="text" id="last_name" name="last_name" placeholder="Last Name" v-model="personal.lastname"
            :disabled="!editingPersonalData" />
        </div>
      </div>
      <div style="
          display: flex;
          align-items: center;
          justify-content: space-around;
        ">
        <div id="row">
          <label for="dob">Date Of Birth <span style="color: red">*</span></label>
          <input type="date" id="dob" name="dob" v-model="personal.dob" :disabled="!editingPersonalData" />
        </div>
        <div id="row">
          <label for="gender">Gender <span style="color: red">*</span></label>
          <select name="gender" id="gender" v-model="personal.gender" :disabled="!editingPersonalData">
            <option value="">Gender</option>
            <option value="male">Male</option>
            <option value="female">Female</option>
            <option value="other">Other</option>
          </select>
        </div>
      </div>
      <div style="
          display: flex;
          align-items: center;
          justify-content: space-around;
        ">
        <div id="row">
          <label for="username">Username <span style="color: red">*</span></label>
          <input type="text" id="username" name="username" placeholder="Username" v-model="personal.username"
            :disabled="!editingPersonalData" readonly />
        </div>
        <span style="
            display: flex;
            align-items: center;
            gap: 2px;
            text-wrap: wrap;
            width: 250px;
          "><i class="fa-solid fa-circle-info"></i>
          <p style="color: purple">
            Changes to your preference can be made up to 6 times, with a minimum
            interval of 6 months between changes.
          </p>
        </span>
      </div>
      <div style="float: right; gap: 10px; display: flex; align-items: center">
        <button type="button" style="background: yellowgreen" @click="editPersonal('PersonalData')"
          v-if="!editingPersonalData">
          <i class="fa-solid fa-edit"></i> Edit
        </button>
        <button type="submit" v-if="editingPersonalData" @click="submitData('PersonalData')">
          <i class="fa-solid fa-save" style="margin-right: 5px"></i>Save
        </button>
        <button type="button" v-if="editingPersonalData" @click="cancelData('PersonalData')">
          <i class="fa-solid fa-cancel" style="margin-right: 5px"></i>Cancel
        </button>
      </div>
    </div>
  </form>
  <div id="card">
    <form @submit.prevent="createProfile('communication')">
      <h4>Communication</h4>
      <div style="
          display: flex;
          align-items: center;
          justify-content: space-around;
        ">
        <div id="row">
          <label for="email">Primary Email <span style="color: red">*</span></label>
          <input type="text" id="email" name="email" placeholder="Email" v-model="communication.PrimaryMail" readonly
            :disabled="!editingCommunication" />
        </div>
        <div id="row">
          <label for="email">Alternate Email</label>
          <input type="text" name="email_alt" id="email_alt" placeholder="Alternate Email"
            v-model="communication.AltMail" :disabled="!editingCommunication" />
        </div>
      </div>
      <div style="
          display: flex;
          align-items: center;
          justify-content: space-around;
        ">
        <div id="row">
          <label for="phone">Primary Mobile Number <span style="color: red">*</span></label>
          <div style="display: flex; align-items: center; gap: 10px">
            <select name="phone_code" id="phone_code" style="width: 100px" v-model="communication.CountryCode"
              :disabled="!editingCommunication">
              <option value="+91">🇮🇳 India (+91)</option>
              <option value="+93">🇦🇫 Afghanistan (+93)</option>
              <option value="+355">🇦🇱 Albania (+355)</option>
              <option value="+213">🇩🇿 Algeria (+213)</option>
              <option value="+376">🇦🇩 Andorra (+376)</option>
              <option value="+244">🇦🇴 Angola (+244)</option>
              <option value="+54">🇦🇷 Argentina (+54)</option>
              <option value="+374">🇦🇲 Armenia (+374)</option>
              <option value="+61">🇦🇺 Australia (+61)</option>
              <option value="+43">🇦🇹 Austria (+43)</option>
              <option value="+994">🇦🇿 Azerbaijan (+994)</option>
              <option value="+973">🇧🇭 Bahrain (+973)</option>
              <option value="+880">🇧🇩 Bangladesh (+880)</option>
              <option value="+375">🇧🇾 Belarus (+375)</option>
              <option value="+32">🇧🇪 Belgium (+32)</option>
              <option value="+501">🇧🇿 Belize (+501)</option>
              <option value="+229">🇧🇯 Benin (+229)</option>
              <option value="+975">🇧🇹 Bhutan (+975)</option>
              <option value="+591">🇧🇴 Bolivia (+591)</option>
              <option value="+387">🇧🇦 Bosnia & Herzegovina (+387)</option>
              <option value="+267">🇧🇼 Botswana (+267)</option>
              <option value="+55">🇧🇷 Brazil (+55)</option>
              <option value="+673">🇧🇳 Brunei (+673)</option>
              <option value="+359">🇧🇬 Bulgaria (+359)</option>
              <option value="+226">🇧🇫 Burkina Faso (+226)</option>
              <option value="+257">🇧🇮 Burundi (+257)</option>
              <option value="+855">🇰🇭 Cambodia (+855)</option>
              <option value="+237">🇨🇲 Cameroon (+237)</option>
              <option value="+1">🇨🇦 Canada (+1)</option>
              <option value="+238">🇨🇻 Cape Verde (+238)</option>
              <option value="+236">🇨🇫 Central African Republic (+236)</option>
              <option value="+235">🇹🇩 Chad (+235)</option>
              <option value="+56">🇨🇱 Chile (+56)</option>
              <option value="+86">🇨🇳 China (+86)</option>
              <option value="+57">🇨🇴 Colombia (+57)</option>
              <option value="+269">🇰🇲 Comoros (+269)</option>
              <option value="+242">🇨🇬 Congo - Brazzaville (+242)</option>
              <option value="+243">🇨🇩 Congo - Kinshasa (+243)</option>
              <option value="+682">🇨🇰 Cook Islands (+682)</option>
              <option value="+506">🇨🇷 Costa Rica (+506)</option>
              <option value="+385">🇭🇷 Croatia (+385)</option>
              <option value="+53">🇨🇺 Cuba (+53)</option>
              <option value="+357">🇨🇾 Cyprus (+357)</option>
              <option value="+420">🇨🇿 Czech Republic (+420)</option>
              <option value="+45">🇩🇰 Denmark (+45)</option>
              <option value="+253">🇩🇯 Djibouti (+253)</option>
              <option value="+1-767">🇩🇲 Dominica (+1-767)</option>
              <option value="+1-809">🇩🇴 Dominican Republic (+1-809)</option>
              <option value="+593">🇪🇨 Ecuador (+593)</option>
              <option value="+20">🇪🇬 Egypt (+20)</option>
              <option value="+503">🇸🇻 El Salvador (+503)</option>
              <option value="+240">🇬🇶 Equatorial Guinea (+240)</option>
              <option value="+291">🇪🇷 Eritrea (+291)</option>
              <option value="+372">🇪🇪 Estonia (+372)</option>
              <option value="+251">🇪🇹 Ethiopia (+251)</option>
              <option value="+679">🇫🇯 Fiji (+679)</option>
              <option value="+358">🇫🇮 Finland (+358)</option>
              <option value="+33">🇫🇷 France (+33)</option>
              <option value="+241">🇬🇦 Gabon (+241)</option>
              <option value="+220">🇬🇲 Gambia (+220)</option>
              <option value="+995">🇬🇪 Georgia (+995)</option>
              <option value="+49">🇩🇪 Germany (+49)</option>
              <option value="+233">🇬🇭 Ghana (+233)</option>
              <option value="+30">🇬🇷 Greece (+30)</option>
              <option value="+502">🇬🇹 Guatemala (+502)</option>
              <option value="+44">🇬🇧 United Kingdom (+44)</option>
              <option value="+1">🇺🇸 United States (+1)</option>
            </select>
            <input type="text" id="phone" name="phone" placeholder="Mobile Number" v-model="communication.PrimaryNum"
              :disabled="!editingCommunication" />
          </div>
        </div>
        <div id="row">
          <label for="phone">Alternate Mobile Number</label>
          <div style="display: flex; align-items: center; gap: 10px">
            <select name="phone_code" id="phone_code" style="width: 100px" v-model="communication.AltCountryCode"
              :disabled="!editingCommunication">
              <option value="+91">🇮🇳 India (+91)</option>
              <option value="+93">🇦🇫 Afghanistan (+93)</option>
              <option value="+355">🇦🇱 Albania (+355)</option>
              <option value="+213">🇩🇿 Algeria (+213)</option>
              <option value="+376">🇦🇩 Andorra (+376)</option>
              <option value="+244">🇦🇴 Angola (+244)</option>
              <option value="+54">🇦🇷 Argentina (+54)</option>
              <option value="+374">🇦🇲 Armenia (+374)</option>
              <option value="+61">🇦🇺 Australia (+61)</option>
              <option value="+43">🇦🇹 Austria (+43)</option>
              <option value="+994">🇦🇿 Azerbaijan (+994)</option>
              <option value="+973">🇧🇭 Bahrain (+973)</option>
              <option value="+880">🇧🇩 Bangladesh (+880)</option>
              <option value="+375">🇧🇾 Belarus (+375)</option>
              <option value="+32">🇧🇪 Belgium (+32)</option>
              <option value="+501">🇧🇿 Belize (+501)</option>
              <option value="+229">🇧🇯 Benin (+229)</option>
              <option value="+975">🇧🇹 Bhutan (+975)</option>
              <option value="+591">🇧🇴 Bolivia (+591)</option>
              <option value="+387">🇧🇦 Bosnia & Herzegovina (+387)</option>
              <option value="+267">🇧🇼 Botswana (+267)</option>
              <option value="+55">🇧🇷 Brazil (+55)</option>
              <option value="+673">🇧🇳 Brunei (+673)</option>
              <option value="+359">🇧🇬 Bulgaria (+359)</option>
              <option value="+226">🇧🇫 Burkina Faso (+226)</option>
              <option value="+257">🇧🇮 Burundi (+257)</option>
              <option value="+855">🇰🇭 Cambodia (+855)</option>
              <option value="+237">🇨🇲 Cameroon (+237)</option>
              <option value="+1">🇨🇦 Canada (+1)</option>
              <option value="+238">🇨🇻 Cape Verde (+238)</option>
              <option value="+236">🇨🇫 Central African Republic (+236)</option>
              <option value="+235">🇹🇩 Chad (+235)</option>
              <option value="+56">🇨🇱 Chile (+56)</option>
              <option value="+86">🇨🇳 China (+86)</option>
              <option value="+57">🇨🇴 Colombia (+57)</option>
              <option value="+269">🇰🇲 Comoros (+269)</option>
              <option value="+242">🇨🇬 Congo - Brazzaville (+242)</option>
              <option value="+243">🇨🇩 Congo - Kinshasa (+243)</option>
              <option value="+682">🇨🇰 Cook Islands (+682)</option>
              <option value="+506">🇨🇷 Costa Rica (+506)</option>
              <option value="+385">🇭🇷 Croatia (+385)</option>
              <option value="+53">🇨🇺 Cuba (+53)</option>
              <option value="+357">🇨🇾 Cyprus (+357)</option>
              <option value="+420">🇨🇿 Czech Republic (+420)</option>
              <option value="+45">🇩🇰 Denmark (+45)</option>
              <option value="+253">🇩🇯 Djibouti (+253)</option>
              <option value="+1-767">🇩🇲 Dominica (+1-767)</option>
              <option value="+1-809">🇩🇴 Dominican Republic (+1-809)</option>
              <option value="+593">🇪🇨 Ecuador (+593)</option>
              <option value="+20">🇪🇬 Egypt (+20)</option>
              <option value="+503">🇸🇻 El Salvador (+503)</option>
              <option value="+240">🇬🇶 Equatorial Guinea (+240)</option>
              <option value="+291">🇪🇷 Eritrea (+291)</option>
              <option value="+372">🇪🇪 Estonia (+372)</option>
              <option value="+251">🇪🇹 Ethiopia (+251)</option>
              <option value="+679">🇫🇯 Fiji (+679)</option>
              <option value="+358">🇫🇮 Finland (+358)</option>
              <option value="+33">🇫🇷 France (+33)</option>
              <option value="+241">🇬🇦 Gabon (+241)</option>
              <option value="+220">🇬🇲 Gambia (+220)</option>
              <option value="+995">🇬🇪 Georgia (+995)</option>
              <option value="+49">🇩🇪 Germany (+49)</option>
              <option value="+233">🇬🇭 Ghana (+233)</option>
              <option value="+30">🇬🇷 Greece (+30)</option>
              <option value="+502">🇬🇹 Guatemala (+502)</option>
              <option value="+44">🇬🇧 United Kingdom (+44)</option>
              <option value="+1">🇺🇸 United States (+1)</option>


            </select>
            <input type="text" name="phone_alt" id="phone_alt" placeholder="Alternate Mobile Number"
              v-model="communication.AltNum" :disabled="!editingCommunication" />
          </div>
        </div>
      </div>
      <div style="
          display: flex;
          align-items: center;
          justify-content: space-around;
        ">
        <div id="rows" style="
            display: flex;
            flex-direction: row;
            align-items: center;
            gap: 20px;
          ">
          <h5>Preferred Mobile to Contact:</h5>
          <div style="display: flex; align-items: center; gap: 10px">
            <label for="sim1" style="
                display: flex;
                align-items: center;
                gap: 5px;
                cursor: pointer;
              ">
              <i class="fa-solid fa-sim-card" style="color: #007bff; font-size: 18px"></i>
              Pimary
            </label>
            <input type="radio" v-model="communication.pre_mobile" id="sim1" value="sim1"
              :disabled="!editingCommunication" />
          </div>
          <div style="display: flex; align-items: center; gap: 10px">
            <label for="sim2" style="
                display: flex;
                align-items: center;
                gap: 5px;
                cursor: pointer;
              ">
              <i class="fa-solid fa-sim-card" style="color: #007bff; font-size: 18px"></i>
              Alternate
            </label>
            <input type="radio" v-model="communication.pre_mobile" id="sim2" value="sim2"
              :disabled="!editingCommunication" />
          </div>
        </div>
        <div id="rows" style="
            display: flex;
            flex-direction: row;
            align-items: center;
            gap: 20px;
          ">
          <h5>Preferred Email to Contact:</h5>
          <div style="display: flex; align-items: center; gap: 10px">
            <label for="sim1" style="
                display: flex;
                align-items: center;
                gap: 5px;
                cursor: pointer;
              ">
              <i class="fa-solid fa-envelope" style="color: #007bff; font-size: 18px"></i>
              Primary
            </label>
            <input type="radio" v-model="communication.pre_mail" value="mail1" id="mail1"
              :disabled="!editingCommunication" />
          </div>
          <div style="display: flex; align-items: center; gap: 10px">
            <label for="sim2" style="
                display: flex;
                align-items: center;
                gap: 5px;
                cursor: pointer;
              ">
              <i class="fa-solid fa-envelope" style="color: #007bff; font-size: 18px"></i>
              Alternate
            </label>
            <input type="radio" v-model="communication.pre_mail" value="mail2" id="mail1"
              :disabled="!editingCommunication" />
          </div>
        </div>
      </div>
      <div style="float: right; gap: 10px; display: flex; align-items: center">
        <button type="button" style="background: yellowgreen" @click="editPersonal('communication')"
          v-if="!editingCommunication">
          <i class="fa-solid fa-edit"></i> Edit
        </button>
        <button type="button" v-if="editingCommunication" @click="submitData('communication')">
          <i class="fa-solid fa-save" style="margin-right: 5px"></i>Save
        </button>
        <button type="button" v-if="editingCommunication" @click="cancelData('communication')">
          <i class="fa-solid fa-cancel" style="margin-right: 5px"></i>Cancel
        </button>
      </div>
    </form>
  </div>
  <div id="card">
    <form @submit.prevent="createProfile('education')">
      <h4>Education</h4>
      <div class="add">

        <div style="display: flex; align-items: center; justify-content: space-around;"></div>

        <div style="
          display: flex;
          align-items: center;
          justify-content: space-around;
        ">
          <div id="row">
            <label for="education">Education Level <span style="color: red">*</span></label>
            <select v-model="education.level" required :disabled="!editingEducation">
              <option value="">Select Education Level</option>
              <option value="school">School</option>
              <option value="high_school">High School</option>
              <option value="diploma">Diploma</option>
              <option value="bachelors">Bachelors</option>
              <option value="masters">Masters</option>
              <option value="phd">PhD</option>
            </select>
          </div>

          <div id="row">
            <label for="education">Education Stream <span style="color: red">*</span></label>
            <select v-model="education.stream" required :disabled="!editingEducation">
              <option value="">Select Education Stream</option>
              <option value="science">Science</option>
              <option value="commerce">Commerce</option>
              <option value="arts">Arts</option>
              <option value="engineering">Engineering</option>
              <option value="medical">Medical</option>
              <option value="law">Law</option>
              <option value="management">Management</option>
              <option value="other">Other</option>
            </select>
          </div>
        </div>

        <div style="
            display: flex;
            align-items: center;
            justify-content: space-around;
          ">
          <div id="row">
            <label for="education">Education Institute <span style="color: red">*</span></label>
            <input type="text" v-model="education.institute" placeholder="Education Institute" required
              :disabled="!editingEducation" />
          </div>

          <div id="row">
            <label for="education">Education Percentage <span style="color: red">*</span></label>
            <input type="text" v-model="education.percentage" placeholder="Education Percentage" required
              :disabled="!editingEducation" />
          </div>
        </div>

        <div style="
            display: flex;
            align-items: center;
            justify-content: space-around;
          ">
          <div id="row">
            <label for="education">Education Start Year <span style="color: red">*</span></label>
            <input type="month" v-model="education.startYear" required :disabled="!editingEducation" />
          </div>

          <div id="row">
            <label for="education">Education End Year <span style="color: red">*</span></label>
            <input type="month" v-model="education.endYear" required :disabled="!editingEducation" />
          </div>
        </div>
      </div>

      <div style="float: right; gap: 10px; display: flex; align-items: center">
        <button type="button" style="background: yellowgreen" @click="editPersonal('education')"
          v-if="!editingEducation">
          <i class="fa-solid fa-edit"></i> Edit
        </button>
        <button type="button" v-if="editingEducation" @click="submitData('education')">
          <i class="fa-solid fa-save" style="margin-right: 5px"></i>Save
        </button>
        <button type="button" v-if="editingEducation" @click="cancelData('education')">
          <i class="fa-solid fa-cancel" style="margin-right: 5px"></i>Cancel
        </button>
      </div>
    </form>
  </div>

  <div id="card">
    <form @submit.prevent="createProfile('socialAccount')">
      <h4>Social and Education Engagement</h4>
      <div id="links" style="
          display: flex;
          align-items: center;
          justify-content: space-around;
          flex-wrap: wrap;
        ">
        <div v-for="(link, index) in links" :key="index" id="row">
          <label :for="link.domain">{{ link.domain }}</label>
          <div style="display: flex; align-items: center; gap: 10px">
            <img rel="icon" :src="link.favicon" alt="Logo" type="image/x-icon"
              style="width: 30px; height: 30px; object-fit: cover" />
            <input type="text" v-model="link.url" style="flex-grow: 1" />
            <button type="button" @click="removeLink(index)" style="background: red" v-if="editingSocialAccount">
              <i class="fa-solid fa-trash"></i>
            </button>
          </div>
        </div>
      </div>
      <div style="float: right; gap: 10px; display: flex; align-items: center">
        <button type="button" v-if="editingSocialAccount" @click="addNewAccount">
          <i class="fa-solid fa-add"></i> Add More Account
        </button>
        <button type="button" style="background: yellowgreen" @click="editPersonal('socialAccount')"
          v-if="!editingSocialAccount">
          <i class="fa-solid fa-edit"></i> Edit
        </button>
        <button type="button" v-if="editingSocialAccount" @click="submitData('socialAccount')">
          <i class="fa-solid fa-save" style="margin-right: 5px"></i>Save
        </button>
        <button type="button" v-if="editingSocialAccount" @click="cancelData('socialAccount')">
          <i class="fa-solid fa-cancel" style="margin-right: 5px"></i>Cancel
        </button>
      </div>

      <div v-if="showInput" style="margin-top: 20px; display: flex; align-items: center; gap: 10px">
        <input type="text" v-model="newLink" placeholder="Enter profile link (e.g., https://www.facebook.com)"
          style="width: 300px; padding: 10px" />
        <button type="button" @click="addLink" style="background-color: green; border-radius: 50%">
          <i class="fa-solid fa-add"></i>
        </button>
        <button type="button" @click="cancelInput" style="background-color: red; border-radius: 50%">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>
    </form>
  </div>

  <div id="card">
    <h4>Account Details</h4>
    <div style="display: flex; align-items: center; justify-content: space-around">
      <div id="rows">
        <h5>Account Creation Date :</h5>
        <h6 style="
            padding: 10px;
            box-shadow: 0px 0px 1px 1px orangered;
            background-color: #fff;
            border-radius: 20px;
          ">
          {{upd.AccountCreationDate}}
        </h6>
      </div>
      <div id="rows">
        <h5>Last Updated :</h5>
        <h6 style="
            padding: 10px;
            box-shadow: 0px 0px 1px 1px orangered;
            background-color: #fff;
            border-radius: 20px;
          ">
          {{upd.LastUpdated}}
        </h6>
      </div>
    </div>
  </div>
</template>

<script>
import apiClient from '@/api.js';
export default {
  name: 'Profile',
  data() {
    return {
      preview: null,
      selectedImg:false,
      preview_avatar: null,
      avatars: [
        require('@/assets/3d-avatar_665280-46959.avif'),
        require('@/assets/52324766008_8e80df6317_b.jpg'),
        require('@/assets/hipster-man-face-round-icon-vector-illustration-cartoon-style_1142-162963.avif'),
        require('@/assets/hipster-man-with-beard-glasses-vector-illustration-cartoon-style_1142-64996.avif'),
        require('@/assets/man-avatar-icon-free-vector.jpg'),
        require('@/assets/OIP.jpg'),
        require('@/assets/pngtree-man-avatar-image-for-profile-png-image_13001882.png'),
        require('@/assets/vibrant-cartoon-illustration-bearded-man-with-glasses_899449-66309.avif'),
      ],
      links: [],
      showInput: false,
      editingPersonalData: false,
      editingCommunication: false,
      editingEducation: false,
      editingSocialAccount: false,
      editingPersonalImage: false,
     
      newLink: "",
      upd: {
        AccountCreationDate: '',
        LastUpdated: ''
      },
      personal: {
        firstname: '', lastname: '', dob: '', gender: '', username: '',  action: ''
      },
      communication: {
        PrimaryMail: '', AltMail: '', PrimaryNum: '', AltNum: '', CountryCode: '', AltCountryCode: '', pre_mobile: '',  action: ''
      },
      education: {
        level: '', stream: '', institute: '', percentage: '', startYear: '', endYear: '',action: ''
      },
      Image: {
        subject_image: '',
      },

    };
  },
  methods: {



    
    async getProfile() {

      if (!localStorage.getItem('token')) {
        this.message = "You must be logged in to view your profile.";
        // Optionally redirect to login page
        // this.$router.push('/login');
        return;
      }
      try {
        const username = this.$route.params.username;

        const response = await apiClient.get('/user/dashboard/profile', {
          headers: {
            "Content-Type": "application/json",
          },
          withCredentials: true
        });
        this.personal = { ...response.data.personal };
        this.communication = { ...response.data.communication };
        this.education = { ...response.data.education };
        this.links = response.data.social || [];
        this.Image = { ...response.data.Image };
        this.upd = {
          AccountCreationDate: response.data.AccountCreationDate,
          LastUpdated: response.data.LastUpdated
         };

        console.log("Image data =>", this.Image.subject_image);

      } catch (error) {
        console.error("Error fetching profile data:", error);
      }
    },
async createProfile(sectionType) {
  try {
    
    const payload = {};
    const username = this.personal.username || this.$route.params.username;

    if (sectionType === "PersonalData") {
      payload.personal = this.personal;
    } else if (sectionType === "communication") {
      payload.communication = this.communication;
    } else if (sectionType === "education") {
      payload.education = this.education;
    } else if (sectionType === "socialAccount") {
      payload.links = this.links;
    } else if (sectionType === "PersonalImage" && this.Image.subject_image) {
      payload.Image = { subject_image: this.Image.subject_image };
    } else {
      alert("No valid data to submit.");
      return;
    }

    const response = await apiClient.put(
      '/user/dashboard/profile',
      payload,{
        headers: {
          "Content-Type": "application/json"
        },
        withCredentials: true
      }
    );

    if (response.status === 200) {
      alert("Profile updated successfully!");
      this.getProfile();
      if (sectionType === "PersonalImage") {
        this.editingPersonalImage = false;
        this.preview = null;
        this.selectedImg = false;
      }
    }
  } catch (error) {
    console.error("Error submitting profile:", error);
    alert("An error occurred while submitting the form.");
  }
},



    editPersonal(data) {
      this[`editing${data.charAt(0).toUpperCase() + data.slice(1)}`] = true;
    },
    submitData(data) {
      this[`editing${data.charAt(0).toUpperCase() + data.slice(1)}`] = false;
      this.createProfile(data);
    },
    cancelData(data) {
      this[`editing${data.charAt(0).toUpperCase() + data.slice(1)}`] = false;
      this.getProfile();
    },
    addNewAccount() {
      this.showInput = true;
    },
    cancelInput() {
      this.showInput = false;
      this.newLink = "";
    },
    addLink() {
      try {
        const url = new URL(this.newLink);
        const domain = url.hostname.replace("www.", "");
        const favicon = `${url.protocol}//${url.hostname}/favicon.ico`;
        this.links.push({ domain, url: this.newLink, favicon });
        this.newLink = "";
        this.showInput = false;
      } catch (err) {
        alert("Invalid URL. Please enter a valid profile link.");
      }
    },
    removeLink(index) {
      this.links.splice(index, 1);
    },

    preview_avatar(img) {
      this.preview = img;
      this.Image.subject_image=img;
      this.selectedImg=true;
    
    },
    preview_img() {
      const file = this.$refs.personalImg?.files[0];
      if (file) {
        const reader = new FileReader();
        reader.onload = () => {
          this.preview = reader.result;
          this.Image.subject_image=reader.result;  
          this.selectedImg=true;
        };
        reader.readAsDataURL(file);
      } else {
        alert("Please select an image file.");
      }
    },
    clear_img() {
      this.preview = null;
      this.selectedImg = false;
      this.Image.subject_image = '';
      if (this.$refs.personalImg) {
        this.$refs.personalImg.value = null;
      }
    },
    saveProfileImage() {
      if (this.Image.subject_image) {
        this.createProfile('PersonalImage');
      } else {
        this.Image.subject_image = null;
        this.createProfile('PersonalImage');
      }
    },
    cancelProfileImage() {
      this.editingPersonalImage = false;
      this.preview = null;
      this.selectedImg = false;
      this.getProfile();
    },
    select_img() {
      this.$refs.personalImg.click();
    }
  },
  mounted() {
    this.getProfile();
  },
};

</script>

<style scoped>
#rows {
  display: flex;

  align-items: center;
  gap: 10px;
}

#rows h5 {
  font-size: 16px;
  font-weight: bold;
  color: #333;
}

#rows>div {
  display: flex;
  align-items: center;
  gap: 30px;
}

#rows label {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 14px;
  font-weight: 500;
  color: #555;
  cursor: pointer;
}

#rows i {
  font-size: 18px;
  color: #007bff;
  /* Icon color */
}

#rows input[type="radio"] {
  cursor: pointer;
  accent-color: #007bff;
  /* Radio button color */
  transform: scale(1.2);
  /* Slightly larger radio button */
}

#row {
  margin-bottom: 15px;
  display: flex;
  width: 500px;
  flex-direction: column;
}

label {
  font-size: 14px;
  font-weight: bold;
  margin-bottom: 5px;
  color: #333;
}

input[type="text"],
input[type="month"],
input[type="date"],
select {
  width: 100%;
  padding: 10px;
  font-size: 14px;
  border: 1px solid #ccc;
  border-radius: 5px;
  box-sizing: border-box;
  transition: border-color 0.3s ease-in-out;
}

input[type="text"]:focus,
input[type="month"]:focus,
input[type="date"]:focus,
select:focus {
  border-color: #007bff;
  outline: none;
}

select {
  background-color: #fff;
  appearance: none;
  /* Remove default dropdown arrow for consistency */
  cursor: pointer;
}

option {
  font-size: 14px;
}

#gender option:first-child {
  color: #aaa;
}

button {
  padding: 10px 15px;
  font-size: 14px;
  color: #fff;
  background-color: #007bff;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  transition: background-color 0.3s ease-in-out;
}

button:hover {
  background-color: #0056b3;
}

#avatar .cards {
  cursor: pointer;
  transition: transform 0.2s;
}

#avatar .cards:hover {
  transform: scale(1.1);
  transition: transform 0.2s;
  border: 1px solid greenyellow;
}

/* Hover details container */
#preview_img:hover {
  transform: scale(1.1);
  transition: transform 0.2s;
  cursor: pointer;
  border: 1px solid purple;
}

.cards {
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  padding: 20px;
  min-width: 100px;
  max-width: 120px;
  min-height: 100px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
}

.cards img {
  width: 100px;
  height: 100px;
  object-fit: cover;
  padding: 0px;
}

#profile_img i {
  transform: translate3d(0px, 0px, 0px);
  margin-bottom: 1px;
}

#profile_img i:hover {
  transform: translate3d(0px, -5px, 0px);
  transition: transform 0.2s;
  cursor: pointer;
}

#avatar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
  min-width: none;
  max-width: 700px;
  overflow-y: auto;
  padding: 10px;
  overflow-x: hidden;
  height: 300px;
}

.cards p {
  margin: 0;
  font-size: 1.2em;
}

.cards i {
  font-size: 4em;
  color: #4caf50;
  margin-bottom: 1px;
}

#card {
  padding: 20px;
  background: #f1f2f6;
  border-radius: 15px;
  box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);

  gap: 20px;

  margin-bottom: 20px;
}

#card p {
  font-size: 1rem;
  color: #636e72;
  margin: 10px;
}
</style>
